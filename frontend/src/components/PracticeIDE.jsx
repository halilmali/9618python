import React, { useEffect, useState } from 'react'
import CodeMirror from '@uiw/react-codemirror'
import { python } from '@codemirror/lang-python'
import { oneDark } from '@codemirror/theme-one-dark'
import {
  ArrowLeft,
  Check,
  CheckCircle2,
  ClipboardCopy,
  Eye,
  FileText,
  FolderOpen,
  Lightbulb,
  Loader2,
  Play,
  RotateCcw,
  ShieldCheck,
  Terminal,
  XCircle,
} from 'lucide-react'
import MarkdownText from './MarkdownText'
import { gradePythonCode, runPythonCode } from '../utils/pythonRunner'

export default function PracticeIDE({
  question,
  initialSandboxCode = '',
  savedCode,
  onSaveCode,
  onGraded,
  onBack,
  backLabel = 'Back to Lesson',
}) {
  const isSandbox = !question
  const [code, setCode] = useState(
    isSandbox ? initialSandboxCode : savedCode ?? question.starterCode
  )
  const [stdin, setStdin] = useState(isSandbox ? '' : question.defaultStdin || '')
  const [files, setFiles] = useState(
    isSandbox ? { 'Notes.txt': 'Sample line 1\nSample line 2\n' } : { ...(question.files || {}) }
  )
  const [activeFileName, setActiveFileName] = useState(
    Object.keys(isSandbox ? { 'Notes.txt': '' } : question.files || {})[0] || ''
  )
  const [leftTab, setLeftTab] = useState('prompt') // prompt | files | hints | solution
  const [bottomTab, setBottomTab] = useState('console') // console | grader | workspace
  const [revealedHints, setRevealedHints] = useState(0)
  const [showSolution, setShowSolution] = useState(false)

  const [isRunning, setIsRunning] = useState(false)
  const [isGrading, setIsGrading] = useState(false)
  const [runResult, setRunResult] = useState(null)
  const [gradeResult, setGradeResult] = useState(null)
  const [copiedEvidence, setCopiedEvidence] = useState(false)

  useEffect(() => {
    if (isSandbox) {
      setCode(initialSandboxCode || '# Free Python 3 Sandbox\nprint("Hello Cambridge 9618!")\n')
      setLeftTab('files')
      setBottomTab('console')
      setRunResult(null)
      setGradeResult(null)
    } else {
      setCode(savedCode ?? question.starterCode)
      setStdin(question.defaultStdin || '')
      const qFiles = { ...(question.files || {}) }
      setFiles(qFiles)
      setActiveFileName(Object.keys(qFiles)[0] || '')
      setLeftTab('prompt')
      setBottomTab('console')
      setRevealedHints(0)
      setShowSolution(false)
      setRunResult(null)
      setGradeResult(null)
    }
  }, [question?.id, isSandbox, initialSandboxCode])

  const handleCodeChange = (val) => {
    setCode(val)
    if (!isSandbox && onSaveCode) {
      onSaveCode(question.id, val)
    }
  }

  const handleRun = async () => {
    setIsRunning(true)
    setBottomTab('console')
    try {
      const data = await runPythonCode({
        code,
        stdin,
        question,
        files,
      })
      setRunResult(data)
    } catch (err) {
      setRunResult({
        stdout: '',
        stderr: `Failed to run Python: ${err.message}`,
        exitCode: -1,
        durationMs: 0,
        workspaceFiles: {},
      })
    } finally {
      setIsRunning(false)
    }
  }

  const handleGrade = async () => {
    if (isSandbox) return
    setIsGrading(true)
    setBottomTab('grader')
    try {
      const data = await gradePythonCode({
        question,
        code,
        files,
      })
      setGradeResult(data)
      if (onGraded) {
        onGraded(question.id, data)
      }
    } catch (err) {
      setGradeResult({
        earnedMarks: 0,
        totalMarks: question.marks,
        allPassed: false,
        results: [{ name: 'Execution error', marks: question.marks, earned: 0, passed: false, error: err.message }],
      })
    } finally {
      setIsGrading(false)
    }
  }

  const handleCopyEvidence = () => {
    const title = isSandbox ? 'Sandbox Program' : question.title
    const out = runResult
      ? `${runResult.stdout || ''}${runResult.stderr ? `\n[STDERR]\n${runResult.stderr}` : ''}`
      : '(Run code first to capture console output)'
    const doc = `## ${title}\n\n### Python Source Code\n\`\`\`python\n${code}\n\`\`\`\n\n### Program Test Output\n\`\`\`text\n${out.trim()}\n\`\`\`\n`
    navigator.clipboard.writeText(doc)
    setCopiedEvidence(true)
    setTimeout(() => setCopiedEvidence(false), 1800)
  }

  const handleReset = () => {
    if (isSandbox) return
    handleCodeChange(question.starterCode)
    setFiles({ ...(question.files || {}) })
    setRunResult(null)
    setGradeResult(null)
  }

  const fileNames = Object.keys(files)
  const workspaceFileEntries = Object.entries(runResult?.workspaceFiles || {})

  return (
    <div className="flex flex-col h-full bg-slate-950">
      {/* Top Action Bar */}
      <div className="px-4 py-2.5 bg-slate-900 border-b border-slate-800 flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3 min-w-0">
          {onBack && (
            <button
              onClick={onBack}
              className="px-2.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-300 inline-flex items-center gap-1.5 cursor-pointer"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              {backLabel}
            </button>
          )}
          <div className="min-w-0">
            <div className="flex items-center gap-2">
              <h2 className="text-sm font-bold text-white truncate">
                {isSandbox ? 'Free Python 3 Sandbox' : question.title}
              </h2>
              {!isSandbox && (
                <span className="text-[11px] font-semibold px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-300 border border-emerald-500/30 shrink-0">
                  {question.marks} marks
                </span>
              )}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-2 flex-wrap">
          {!isSandbox && (
            <button
              onClick={handleReset}
              title="Reset to starter code"
              className="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-300 inline-flex items-center gap-1.5 cursor-pointer"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              Reset
            </button>
          )}
          <button
            onClick={handleCopyEvidence}
            className="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 inline-flex items-center gap-1.5 cursor-pointer"
          >
            {copiedEvidence ? (
              <>
                <Check className="w-3.5 h-3.5 text-emerald-400" /> Copied Evidence
              </>
            ) : (
              <>
                <ClipboardCopy className="w-3.5 h-3.5" /> Copy Evidence
              </>
            )}
          </button>
          <button
            onClick={handleRun}
            disabled={isRunning}
            className="px-3.5 py-1.5 rounded-lg bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 font-semibold text-xs inline-flex items-center gap-1.5 cursor-pointer"
          >
            {isRunning ? (
              <Loader2 className="w-3.5 h-3.5 animate-spin" />
            ) : (
              <Play className="w-3.5 h-3.5 fill-current" />
            )}
            Run Python
          </button>
          {!isSandbox && (
            <button
              onClick={handleGrade}
              disabled={isGrading}
              className="px-3.5 py-1.5 rounded-lg bg-emerald-500 hover:bg-emerald-400 disabled:opacity-50 text-slate-950 font-semibold text-xs inline-flex items-center gap-1.5 cursor-pointer"
            >
              {isGrading ? (
                <Loader2 className="w-3.5 h-3.5 animate-spin" />
              ) : (
                <ShieldCheck className="w-3.5 h-3.5" />
              )}
              Check Solution
            </button>
          )}
        </div>
      </div>

      {/* Main Split Workspace */}
      <div className="flex-1 min-h-0 grid grid-cols-1 lg:grid-cols-12">
        {/* Left Panel: Question / Data Files / Hints / Solution */}
        <div className="lg:col-span-5 border-b lg:border-b-0 lg:border-r border-slate-800 flex flex-col min-h-0 bg-slate-900/40">
          <div className="flex border-b border-slate-800 px-2 pt-2 gap-1 bg-slate-900/80">
            {!isSandbox && (
              <button
                onClick={() => setLeftTab('prompt')}
                className={`px-3 py-2 text-xs font-medium rounded-t-lg border-b-2 transition cursor-pointer ${
                  leftTab === 'prompt'
                    ? 'border-emerald-400 text-emerald-300 bg-slate-950/60'
                    : 'border-transparent text-slate-400 hover:text-slate-200'
                }`}
              >
                Question
              </button>
            )}
            <button
              onClick={() => setLeftTab('files')}
              className={`px-3 py-2 text-xs font-medium rounded-t-lg border-b-2 transition cursor-pointer flex items-center gap-1.5 ${
                leftTab === 'files'
                  ? 'border-emerald-400 text-emerald-300 bg-slate-950/60'
                  : 'border-transparent text-slate-400 hover:text-slate-200'
              }`}
            >
              Data Files
              {fileNames.length > 0 && (
                <span className="px-1.5 py-0.2 rounded-full bg-slate-800 text-[10px]">
                  {fileNames.length}
                </span>
              )}
            </button>
            {!isSandbox && (
              <>
                <button
                  onClick={() => setLeftTab('hints')}
                  className={`px-3 py-2 text-xs font-medium rounded-t-lg border-b-2 transition cursor-pointer ${
                    leftTab === 'hints'
                      ? 'border-amber-400 text-amber-300 bg-slate-950/60'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  Hints ({question.hints.length})
                </button>
                <button
                  onClick={() => setLeftTab('solution')}
                  className={`px-3 py-2 text-xs font-medium rounded-t-lg border-b-2 transition cursor-pointer ${
                    leftTab === 'solution'
                      ? 'border-cyan-400 text-cyan-300 bg-slate-950/60'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  Solution & Scheme
                </button>
              </>
            )}
          </div>

          <div className="flex-1 overflow-y-auto p-5">
            {leftTab === 'prompt' && !isSandbox && (
              <div className="space-y-5">
                <MarkdownText text={question.prompt} className="text-sm" />

                <div className="pt-4 border-t border-slate-800">
                  <div className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">
                    Automated Mark-Scheme Checks
                  </div>
                  <div className="space-y-1.5">
                    {question.tests.map((t, idx) => (
                      <div
                        key={idx}
                        className="flex items-center justify-between text-xs px-3 py-2 rounded-lg bg-slate-900 border border-slate-800 text-slate-300"
                      >
                        <span>{t.name}</span>
                        <span className="text-emerald-400 font-semibold">
                          [{t.marks}m]
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {leftTab === 'files' && (
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs text-slate-400">
                    Input data files seeded into your working directory:
                  </span>
                  <button
                    onClick={() => {
                      const name = `file_${fileNames.length + 1}.txt`
                      setFiles((prev) => ({ ...prev, [name]: '' }))
                      setActiveFileName(name)
                    }}
                    className="px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-[11px] text-emerald-300 cursor-pointer"
                  >
                    + New File
                  </button>
                </div>

                {fileNames.length === 0 ? (
                  <div className="text-xs text-slate-500 p-4 rounded-lg bg-slate-900 border border-slate-800">
                    No pre-loaded data files for this task. Click "+ New File" if you want to create one.
                  </div>
                ) : (
                  <>
                    <div className="flex flex-wrap gap-1.5">
                      {fileNames.map((fn) => (
                        <button
                          key={fn}
                          onClick={() => setActiveFileName(fn)}
                          className={`px-2.5 py-1 rounded-md text-xs font-mono cursor-pointer flex items-center gap-1.5 ${
                            activeFileName === fn
                              ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40'
                              : 'bg-slate-800 text-slate-300'
                          }`}
                        >
                          <FileText className="w-3 h-3" />
                          {fn}
                        </button>
                      ))}
                    </div>
                    {activeFileName && (
                      <textarea
                        value={files[activeFileName] ?? ''}
                        onChange={(e) =>
                          setFiles((prev) => ({
                            ...prev,
                            [activeFileName]: e.target.value,
                          }))
                        }
                        rows={12}
                        className="w-full rounded-xl bg-slate-950 border border-slate-800 p-3 font-mono text-xs text-slate-200 focus:outline-none focus:border-emerald-500"
                      />
                    )}
                  </>
                )}
              </div>
            )}

            {leftTab === 'hints' && !isSandbox && (
              <div className="space-y-3">
                <p className="text-xs text-slate-400">
                  Stuck? Reveal Paper 4 hints one step at a time.
                </p>
                {question.hints.slice(0, revealedHints).map((hint, idx) => (
                  <div
                    key={idx}
                    className="p-3.5 rounded-xl bg-amber-500/10 border border-amber-500/30 text-xs text-amber-100 flex items-start gap-2.5"
                  >
                    <Lightbulb className="w-4 h-4 text-amber-300 shrink-0 mt-0.5" />
                    <MarkdownText text={hint} className="text-xs text-amber-100" />
                  </div>
                ))}
                {revealedHints < question.hints.length ? (
                  <button
                    onClick={() => setRevealedHints((h) => h + 1)}
                    className="px-4 py-2 rounded-lg bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 text-xs font-semibold cursor-pointer"
                  >
                    Reveal Hint {revealedHints + 1} of {question.hints.length}
                  </button>
                ) : (
                  <div className="text-xs text-slate-500">All hints revealed.</div>
                )}
              </div>
            )}

            {leftTab === 'solution' && !isSandbox && (
              <div className="space-y-4">
                {!showSolution ? (
                  <div className="rounded-xl bg-slate-900 border border-slate-800 p-5 text-center space-y-3">
                    <Eye className="w-7 h-7 text-cyan-400 mx-auto" />
                    <div className="text-sm font-semibold text-white">
                      Try solving it yourself before viewing the mark scheme!
                    </div>
                    <p className="text-xs text-slate-400">
                      Viewing the official Cambridge Python solution early reduces retention, but it's great for comparing your implementation after attempting.
                    </p>
                    <button
                      onClick={() => setShowSolution(true)}
                      className="px-4 py-2 rounded-lg bg-cyan-500/20 hover:bg-cyan-500/30 text-cyan-300 text-xs font-semibold cursor-pointer"
                    >
                      Reveal Model Solution & Mark Scheme
                    </button>
                  </div>
                ) : (
                  <div className="space-y-5">
                    <div>
                      <div className="text-xs font-semibold uppercase tracking-wider text-emerald-400 mb-2">
                        Cambridge 9618 Mark Scheme Breakdown
                      </div>
                      <div className="space-y-1.5">
                        {question.markScheme.map((line, i) => (
                          <div
                            key={i}
                            className="text-xs p-2.5 rounded-lg bg-slate-900 border border-slate-800 text-slate-200"
                          >
                            <MarkdownText text={line} className="text-xs" />
                          </div>
                        ))}
                      </div>
                    </div>

                    <div>
                      <div className="flex items-center justify-between mb-2">
                        <span className="text-xs font-semibold uppercase tracking-wider text-cyan-400">
                          Official Model Solution (Python 3)
                        </span>
                        <button
                          onClick={() => handleCodeChange(question.solutionCode)}
                          className="px-2.5 py-1 rounded bg-cyan-500/20 hover:bg-cyan-500/30 text-cyan-300 text-[11px] font-semibold cursor-pointer"
                        >
                          Load into Editor
                        </button>
                      </div>
                      <pre className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-emerald-200 overflow-x-auto leading-relaxed">
                        {question.solutionCode}
                      </pre>
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Right Panel: CodeMirror Editor + Console/Grader */}
        <div className="lg:col-span-7 flex flex-col min-h-0">
          {/* CodeMirror Editor */}
          <div className="flex-1 min-h-[260px] overflow-hidden border-b border-slate-800 bg-[#282c34]">
            <CodeMirror
              value={code}
              height="100%"
              theme={oneDark}
              extensions={[python()]}
              onChange={handleCodeChange}
              className="h-full text-sm"
              basicSetup={{
                lineNumbers: true,
                highlightActiveLineGutter: true,
                foldGutter: true,
                indentOnInput: true,
                autocompletion: true,
              }}
            />
          </div>

          {/* Bottom Console / Grader / Workspace Output */}
          <div className="h-64 shrink-0 flex flex-col bg-slate-950">
            <div className="flex items-center justify-between px-3 pt-1.5 bg-slate-900 border-b border-slate-800">
              <div className="flex items-center gap-1">
                <button
                  onClick={() => setBottomTab('console')}
                  className={`px-3 py-1.5 text-xs font-medium rounded-t-md border-b-2 cursor-pointer flex items-center gap-1.5 ${
                    bottomTab === 'console'
                      ? 'border-cyan-400 text-cyan-300'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <Terminal className="w-3.5 h-3.5" />
                  Console & Input
                </button>
                {!isSandbox && (
                  <button
                    onClick={() => setBottomTab('grader')}
                    className={`px-3 py-1.5 text-xs font-medium rounded-t-md border-b-2 cursor-pointer flex items-center gap-1.5 ${
                      bottomTab === 'grader'
                        ? 'border-emerald-400 text-emerald-300'
                        : 'border-transparent text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    <ShieldCheck className="w-3.5 h-3.5" />
                    Auto-Grader
                    {gradeResult && (
                      <span
                        className={`px-1.5 py-0.2 rounded text-[10px] font-bold ${
                          gradeResult.allPassed
                            ? 'bg-emerald-500/20 text-emerald-300'
                            : 'bg-amber-500/20 text-amber-300'
                        }`}
                      >
                        {gradeResult.earnedMarks}/{gradeResult.totalMarks}
                      </span>
                    )}
                  </button>
                )}
                <button
                  onClick={() => setBottomTab('workspace')}
                  className={`px-3 py-1.5 text-xs font-medium rounded-t-md border-b-2 cursor-pointer flex items-center gap-1.5 ${
                    bottomTab === 'workspace'
                      ? 'border-indigo-400 text-indigo-300'
                      : 'border-transparent text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <FolderOpen className="w-3.5 h-3.5" />
                  Output Files ({workspaceFileEntries.length})
                </button>
              </div>
              {runResult && (
                <span className="text-[11px] text-slate-500 font-mono">
                  exit {runResult.exitCode} · {runResult.durationMs}ms
                </span>
              )}
            </div>

            <div className="flex-1 overflow-y-auto p-3">
              {bottomTab === 'console' && (
                <div className="grid grid-cols-1 md:grid-cols-3 gap-3 h-full">
                  <div className="md:col-span-2 rounded-lg bg-slate-900 border border-slate-800 p-3 font-mono text-xs overflow-y-auto">
                    {!runResult ? (
                      <span className="text-slate-500">
                        Click "Run Python" to execute solution.py in an isolated Python 3.11 environment...
                      </span>
                    ) : (
                      <div className="space-y-2">
                        {runResult.stdout && (
                          <pre className="text-emerald-200 whitespace-pre-wrap">
                            {runResult.stdout}
                          </pre>
                        )}
                        {runResult.stderr && (
                          <pre className="text-rose-400 whitespace-pre-wrap">
                            {runResult.stderr}
                          </pre>
                        )}
                        {!runResult.stdout && !runResult.stderr && (
                          <span className="text-slate-500">
                            (Program exited cleanly with no console output)
                          </span>
                        )}
                      </div>
                    )}
                  </div>

                  <div className="flex flex-col">
                    <label className="text-[11px] text-slate-400 mb-1 font-medium">
                      Standard Input (stdin lines for input())
                    </label>
                    <textarea
                      value={stdin}
                      onChange={(e) => setStdin(e.target.value)}
                      placeholder="Enter input() lines here..."
                      className="flex-1 rounded-lg bg-slate-900 border border-slate-800 p-2 font-mono text-xs text-slate-200 focus:outline-none focus:border-cyan-500 resize-none"
                    />
                  </div>
                </div>
              )}

              {bottomTab === 'grader' && !isSandbox && (
                <div>
                  {!gradeResult ? (
                    <div className="text-xs text-slate-500 p-3">
                      Click "Check Solution" to grade your code against Cambridge 9618 test cases.
                    </div>
                  ) : (
                    <div className="space-y-2.5">
                      <div
                        className={`px-3.5 py-2 rounded-lg border flex items-center justify-between text-xs font-semibold ${
                          gradeResult.allPassed
                            ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300'
                            : 'bg-amber-500/10 border-amber-500/30 text-amber-300'
                        }`}
                      >
                        <span>
                          {gradeResult.allPassed
                            ? 'All Cambridge Paper 4 tests passed!'
                            : 'Some test cases failed — inspect feedback below.'}
                        </span>
                        <span>
                          Score: {gradeResult.earnedMarks} / {gradeResult.totalMarks} marks
                        </span>
                      </div>
                      {gradeResult.results.map((r, idx) => (
                        <div
                          key={idx}
                          className="p-2.5 rounded-lg bg-slate-900 border border-slate-800 text-xs space-y-1.5"
                        >
                          <div className="flex items-center justify-between">
                            <span className="flex items-center gap-2 font-medium text-slate-200">
                              {r.passed ? (
                                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                              ) : (
                                <XCircle className="w-4 h-4 text-rose-400" />
                              )}
                              {r.name}
                            </span>
                            <span
                              className={
                                r.passed ? 'text-emerald-400 font-semibold' : 'text-rose-400'
                              }
                            >
                              {r.earned}/{r.marks} marks
                            </span>
                          </div>
                          {!r.passed && r.error && (
                            <pre className="p-2 rounded bg-slate-950 text-rose-300 font-mono text-[11px] overflow-x-auto whitespace-pre-wrap">
                              {r.error}
                            </pre>
                          )}
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              )}

              {bottomTab === 'workspace' && (
                <div className="space-y-2">
                  {workspaceFileEntries.length === 0 ? (
                    <div className="text-xs text-slate-500 p-2">
                      Run your program to inspect files created or modified in the workspace (e.g., `.txt` or binary `.dat` files).
                    </div>
                  ) : (
                    workspaceFileEntries.map(([fname, fcontent]) => (
                      <div
                        key={fname}
                        className="rounded-lg bg-slate-900 border border-slate-800 p-3 space-y-1"
                      >
                        <div className="text-xs font-mono font-semibold text-indigo-300">
                          {fname}
                        </div>
                        <pre className="text-[11px] font-mono text-slate-300 whitespace-pre-wrap max-h-28 overflow-y-auto">
                          {fcontent}
                        </pre>
                      </div>
                    ))
                  )}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
