/* Unified Python execution & curriculum loader:
   - Uses FastAPI backend (/api/*) if running locally via `python app.py`
   - Automatically falls back to static `./curriculum.json` + in-browser Pyodide Web Worker for GitHub Pages */

let backendAvailablePromise = null;
let worker = null;
let workerReadyPromise = null;
let msgCounter = 1;
const pending = new Map();

function getWorkerUrl() {
  return new URL('pyodide-worker.js', window.location.href).toString();
}

export async function isBackendAvailable() {
  if (!backendAvailablePromise) {
    backendAvailablePromise = (async () => {
      try {
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), 900);
        const res = await fetch('/api/health', { signal: controller.signal });
        clearTimeout(timer);
        if (!res.ok) return false;
        const data = await res.json();
        return data?.status === 'ok';
      } catch {
        return false;
      }
    })();
  }
  return backendAvailablePromise;
}

function ensureWorker() {
  if (!worker) {
    worker = new Worker(getWorkerUrl());
    worker.onmessage = (event) => {
      const msg = event.data;
      const entry = pending.get(msg.id);
      if (!entry) return;
      clearTimeout(entry.timer);
      pending.delete(msg.id);
      if (msg.type === 'error') {
        entry.reject(new Error(msg.error));
      } else {
        entry.resolve(msg.data ?? true);
      }
    };
    worker.onerror = (err) => {
      for (const [, entry] of pending) {
        clearTimeout(entry.timer);
        entry.reject(new Error(err.message || 'Pyodide worker crashed'));
      }
      pending.clear();
      worker = null;
      workerReadyPromise = null;
    };
  }
  return worker;
}

function resetWorkerAfterTimeout() {
  if (worker) {
    worker.terminate();
    worker = null;
  }
  workerReadyPromise = null;
  for (const [, entry] of pending) {
    clearTimeout(entry.timer);
    entry.reject(new Error('Execution timed out after 5 seconds.'));
  }
  pending.clear();
}

export function preloadPyodide() {
  if (workerReadyPromise) return workerReadyPromise;
  workerReadyPromise = new Promise((resolve, reject) => {
    const w = ensureWorker();
    const id = msgCounter++;
    const timer = setTimeout(() => {
      pending.delete(id);
      reject(new Error('Pyodide initialization timed out.'));
    }, 60000);
    pending.set(id, { resolve, reject, timer });
    w.postMessage({ id, type: 'init' });
  });
  return workerReadyPromise;
}

function callWorker(payload, timeoutMs = 5000) {
  return preloadPyodide().then(
    () =>
      new Promise((resolve, reject) => {
        const w = ensureWorker();
        const id = msgCounter++;
        const timer = setTimeout(() => {
          pending.delete(id);
          resetWorkerAfterTimeout();
          reject(new Error('TIMEOUT'));
        }, timeoutMs);
        pending.set(id, { resolve, reject, timer });
        w.postMessage({ ...payload, id });
      })
  );
}

export async function loadCurriculum() {
  const hasBackend = await isBackendAvailable();
  if (hasBackend) {
    const res = await fetch('/api/curriculum');
    if (res.ok) {
      const data = await res.json();
      return { ...data, mode: 'fastapi' };
    }
  }
  // Static GitHub Pages mode
  preloadPyodide().catch(() => {});
  const staticUrl = new URL('curriculum.json', window.location.href).toString();
  const res = await fetch(staticUrl);
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} loading curriculum.json`);
  }
  const data = await res.json();
  return { ...data, mode: 'pyodide' };
}

export async function runPythonCode({ code, stdin, question, files }) {
  const hasBackend = await isBackendAvailable();
  if (hasBackend) {
    const res = await fetch('/api/run', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        code,
        stdin,
        questionId: question?.id || null,
        files,
      }),
    });
    return res.json();
  }

  const mergedFiles = { ...(question?.files || {}), ...(files || {}) };
  try {
    return await callWorker({ type: 'run', code, stdin, files: mergedFiles }, 5000);
  } catch (err) {
    if (err.message === 'TIMEOUT') {
      return {
        stdout: '',
        stderr:
          'Execution timed out after 5 seconds (check for infinite loops or missing recursion base case).',
        exitCode: -1,
        timedOut: true,
        durationMs: 5000,
        workspaceFiles: {},
      };
    }
    return {
      stdout: '',
      stderr: `Python runtime error: ${err.message}`,
      exitCode: -1,
      timedOut: false,
      durationMs: 0,
      workspaceFiles: {},
    };
  }
}

export async function gradePythonCode({ question, code, files }) {
  const hasBackend = await isBackendAvailable();
  if (hasBackend) {
    const res = await fetch('/api/grade', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        questionId: question.id,
        code,
        files,
      }),
    });
    return res.json();
  }

  const mergedFiles = { ...(question?.files || {}), ...(files || {}) };
  try {
    return await callWorker(
      {
        type: 'grade',
        questionId: question.id,
        code,
        files: mergedFiles,
        tests: question.tests || [],
      },
      10000
    );
  } catch (err) {
    const msg =
      err.message === 'TIMEOUT'
        ? 'Tests timed out after 10 seconds (infinite loop or infinite recursion).'
        : err.message;
    return {
      questionId: question.id,
      earnedMarks: 0,
      totalMarks: question.marks,
      allPassed: false,
      results: [
        {
          name: 'Execution Error',
          marks: question.marks,
          earned: 0,
          passed: false,
          error: msg,
        },
      ],
    };
  }
}
