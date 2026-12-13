import React, { useMemo, useState } from 'react'
import { ArrowRight, ChevronLeft, ChevronRight, Cpu, Layers, RotateCcw, Terminal } from 'lucide-react'

function buildSortSearchSteps(mode, inputArr, target) {
  const arr = [...inputArr]
  const steps = []
  if (mode === 'insertion') {
    steps.push({ arr: [...arr], active: [], sortedUpTo: 0, msg: 'Initial array. Sub-array [0] is trivially sorted.' })
    for (let i = 1; i < arr.length; i++) {
      const key = arr[i]
      let j = i - 1
      steps.push({ arr: [...arr], active: [i], sortedUpTo: i - 1, msg: `Pick Key = ${key} at index ${i}.` })
      while (j >= 0 && arr[j] > key) {
        arr[j + 1] = arr[j]
        steps.push({ arr: [...arr], active: [j, j + 1], sortedUpTo: i - 1, msg: `arr[${j}] (${arr[j]}) > ${key}: shift right to index ${j + 1}.` })
        j--
      }
      arr[j + 1] = key
      steps.push({ arr: [...arr], active: [j + 1], sortedUpTo: i, msg: `Insert Key = ${key} at index ${j + 1}.` })
    }
    steps.push({ arr: [...arr], active: [], sortedUpTo: arr.length - 1, msg: 'Insertion Sort complete!' })
  } else if (mode === 'bubble') {
    steps.push({ arr: [...arr], active: [], sortedUpTo: -1, msg: 'Initial array. Start optimised Bubble Sort.' })
    let boundary = arr.length - 1
    let swapped = true
    while (swapped && boundary > 0) {
      swapped = false
      for (let i = 0; i < boundary; i++) {
        steps.push({ arr: [...arr], active: [i, i + 1], msg: `Compare arr[${i}]=${arr[i]} and arr[${i + 1}]=${arr[i + 1]}.` })
        if (arr[i] > arr[i + 1]) {
          ;[arr[i], arr[i + 1]] = [arr[i + 1], arr[i]]
          swapped = true
          steps.push({ arr: [...arr], active: [i, i + 1], msg: `Swap! Now arr[${i}]=${arr[i]}, arr[${i + 1}]=${arr[i + 1]}.` })
        }
      }
      boundary--
    }
    steps.push({ arr: [...arr], active: [], msg: 'Bubble Sort complete (Swapped = False or Boundary = 0).' })
  } else {
    const sorted = [...arr].sort((a, b) => a - b)
    let low = 0
    let high = sorted.length - 1
    steps.push({ arr: sorted, low, high, mid: null, msg: `Binary Search for Target = ${target} on sorted array.` })
    let found = false
    while (low <= high) {
      const mid = Math.floor((low + high) / 2)
      steps.push({ arr: sorted, low, high, mid, msg: `Low=${low}, High=${high} -> Mid=${mid} (value ${sorted[mid]}).` })
      if (sorted[mid] === target) {
        steps.push({ arr: sorted, low, high, mid, found: true, msg: `Found ${target} at index ${mid}!` })
        found = true
        break
      } else if (sorted[mid] < target) {
        low = mid + 1
        steps.push({ arr: sorted, low, high, mid, msg: `${sorted[mid]} < ${target}: move Low = Mid + 1 = ${low}.` })
      } else {
        high = mid - 1
        steps.push({ arr: sorted, low, high, mid, msg: `${sorted[mid]} > ${target}: move High = Mid - 1 = ${high}.` })
      }
    }
    if (!found) {
      steps.push({ arr: sorted, low, high, mid: null, msg: `Low (${low}) > High (${high}): return -1 (Not Found).` })
    }
  }
  return steps
}

function buildRecursionFrames(fnMode, xVal, yVal) {
  const frames = []
  const stack = []
  if (fnMode === 'unknown') {
    function simUnknown(x, y) {
      stack.push(`Unknown(${x}, ${y})`)
      frames.push({ stack: [...stack], msg: `Call Unknown(${x}, ${y}) pushed onto call stack.` })
      if (x < y) {
        const sub = simUnknown(x + 1, y)
        const res = sub * 2
        frames.push({ stack: [...stack], msg: `Unwind Unknown(${x}, ${y}): returns ${sub} * 2 = ${res}` })
        stack.pop()
        return res
      } else if (x === y) {
        frames.push({ stack: [...stack], msg: `Base case X == Y (${x} == ${y}): returns 1` })
        stack.pop()
        return 1
      } else {
        const sub = simUnknown(x - 1, y)
        const res = Math.floor(sub / 2)
        frames.push({ stack: [...stack], msg: `Unwind Unknown(${x}, ${y}): returns ${sub} // 2 = ${res}` })
        stack.pop()
        return res
      }
    }
    simUnknown(xVal, yVal)
  } else {
    function simFact(n) {
      stack.push(`Factorial(${n})`)
      frames.push({ stack: [...stack], msg: `Call Factorial(${n}) pushed.` })
      if (n <= 1) {
        frames.push({ stack: [...stack], msg: `Base case Factorial(${n}) returns 1.` })
        stack.pop()
        return 1
      }
      const sub = simFact(n - 1)
      const res = n * sub
      frames.push({ stack: [...stack], msg: `Unwind Factorial(${n}): ${n} * ${sub} = ${res}` })
      stack.pop()
      return res
    }
    simFact(Math.max(0, Math.min(7, xVal)))
  }
  frames.push({ stack: [], msg: 'Call stack empty. Execution complete.' })
  return frames
}

export default function VisualizerLab() {
  const [lab, setLab] = useState('sort-search') // sort-search | queue | linked-list | recursion

  // Sort/Search state
  const [algoMode, setAlgoMode] = useState('insertion')
  const [rawArr, setRawArr] = useState([42, 15, 73, 8, 29, 51])
  const [searchTarget, setSearchTarget] = useState(29)
  const [stepIdx, setStepIdx] = useState(0)

  const sortSteps = useMemo(
    () => buildSortSearchSteps(algoMode, rawArr, searchTarget),
    [algoMode, rawArr, searchTarget]
  )
  const curStep = sortSteps[Math.min(stepIdx, sortSteps.length - 1)]

  // Circular Queue state (size 6)
  const [qArr, setQArr] = useState(['', '', '', '', '', ''])
  const [headPtr, setHeadPtr] = useState(0)
  const [tailPtr, setTailPtr] = useState(0)
  const [numItems, setNumItems] = useState(0)
  const [qInput, setQInput] = useState('TaskA')
  const [qLog, setQLog] = useState('Queue initialised (MaxSize = 6).')

  const handleEnqueue = () => {
    if (numItems === 6) {
      setQLog('Enqueue failed: NumberItems == 6 (Queue Full!).')
      return
    }
    const nextArr = [...qArr]
    nextArr[tailPtr] = qInput || `Item${tailPtr}`
    const nextTail = (tailPtr + 1) % 6
    setQArr(nextArr)
    setTailPtr(nextTail)
    setNumItems(numItems + 1)
    setQLog(`Enqueued "${nextArr[tailPtr]}" at [${tailPtr}]. TailPointer wrapped to ${nextTail}.`)
    setQInput(`T${Math.floor(Math.random() * 90 + 10)}`)
  }

  const handleDequeue = () => {
    if (numItems === 0) {
      setQLog('Dequeue returned "Empty": NumberItems == 0.')
      return
    }
    const val = qArr[headPtr]
    const nextHead = (headPtr + 1) % 6
    setHeadPtr(nextHead)
    setNumItems(numItems - 1)
    setQLog(`Dequeued "${val}" from [${headPtr}]. HeadPointer wrapped to ${nextHead}.`)
  }

  // Linked List state (8 nodes)
  const initLL = () => Array.from({ length: 8 }, (_, i) => ({ Data: 0, NextNode: i < 7 ? i + 1 : -1 }))
  const [llNodes, setLlNodes] = useState(initLL)
  const [startPtr, setStartPtr] = useState(-1)
  const [emptyPtr, setEmptyPtr] = useState(0)
  const [llVal, setLlVal] = useState(25)
  const [llLog, setLlLog] = useState('Empty ordered Linked List ready (StartPointer = -1, EmptyList = 0).')

  const handleLLInsert = () => {
    if (emptyPtr === -1) {
      setLlLog('Insert failed: EmptyList == -1 (No free nodes).')
      return
    }
    const val = Number(llVal)
    const nodes = llNodes.map((n) => ({ ...n }))
    const newPtr = emptyPtr
    const nextEmpty = nodes[emptyPtr].NextNode
    nodes[newPtr].Data = val

    let prev = -1
    let cur = startPtr
    while (cur !== -1 && nodes[cur].Data < val) {
      prev = cur
      cur = nodes[cur].NextNode
    }
    let nextStart = startPtr
    if (prev === -1) {
      nodes[newPtr].NextNode = startPtr
      nextStart = newPtr
    } else {
      nodes[newPtr].NextNode = cur
      nodes[prev].NextNode = newPtr
    }
    setLlNodes(nodes)
    setStartPtr(nextStart)
    setEmptyPtr(nextEmpty)
    setLlLog(`Inserted ${val} at node [${newPtr}]. StartPointer=${nextStart}, EmptyList=${nextEmpty}.`)
  }

  const handleLLDelete = () => {
    const val = Number(llVal)
    const nodes = llNodes.map((n) => ({ ...n }))
    let prev = -1
    let cur = startPtr
    while (cur !== -1 && nodes[cur].Data !== val) {
      prev = cur
      cur = nodes[cur].NextNode
    }
    if (cur === -1) {
      setLlLog(`Value ${val} not found in Linked List.`)
      return
    }
    let nextStart = startPtr
    if (prev === -1) {
      nextStart = nodes[cur].NextNode
    } else {
      nodes[prev].NextNode = nodes[cur].NextNode
    }
    nodes[cur].NextNode = emptyPtr
    setLlNodes(nodes)
    setStartPtr(nextStart)
    setEmptyPtr(cur)
    setLlLog(`Deleted ${val} from node [${cur}] and returned [${cur}] to EmptyList.`)
  }

  const llChain = useMemo(() => {
    const res = []
    let cur = startPtr
    let guard = 0
    while (cur !== -1 && guard < 10) {
      res.push({ idx: cur, data: llNodes[cur].Data })
      cur = llNodes[cur].NextNode
      guard++
    }
    return res
  }, [llNodes, startPtr])

  // Recursion state
  const [recMode, setRecMode] = useState('unknown')
  const [recX, setRecX] = useState(10)
  const [recY, setRecY] = useState(14)
  const [recStep, setRecStep] = useState(0)
  const recFrames = useMemo(() => buildRecursionFrames(recMode, recX, recY), [recMode, recX, recY])
  const curRec = recFrames[Math.min(recStep, recFrames.length - 1)]

  return (
    <div className="p-6 lg:p-8 max-w-6xl mx-auto space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-800 pb-4">
        <div>
          <h1 className="text-2xl font-bold text-white flex items-center gap-2">
            <Cpu className="w-6 h-6 text-cyan-400" />
            Interactive Algorithm & ADT Visualizer Lab
          </h1>
          <p className="text-xs text-slate-400 mt-1">
            Inspect pointer arithmetic, array shifts, and recursion stack frames just as tested in Paper 4.
          </p>
        </div>

        <div className="flex flex-wrap gap-2">
          {[
            { id: 'sort-search', label: 'Sorting & Binary Search' },
            { id: 'queue', label: 'Circular Queue' },
            { id: 'linked-list', label: 'Array Linked List' },
            { id: 'recursion', label: 'Recursion Stack' },
          ].map((t) => (
            <button
              key={t.id}
              onClick={() => setLab(t.id)}
              className={`px-3.5 py-2 rounded-lg text-xs font-semibold cursor-pointer transition ${
                lab === t.id
                  ? 'bg-cyan-500 text-slate-950'
                  : 'bg-slate-900 border border-slate-800 text-slate-300 hover:bg-slate-800'
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>
      </div>

      {/* LAB 1: SORT & BINARY SEARCH */}
      {lab === 'sort-search' && (
        <div className="rounded-2xl bg-slate-900 border border-slate-800 p-6 space-y-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="flex gap-2">
              {[
                { id: 'insertion', label: 'Insertion Sort' },
                { id: 'bubble', label: 'Optimised Bubble Sort' },
                { id: 'binary', label: 'Binary Search' },
              ].map((m) => (
                <button
                  key={m.id}
                  onClick={() => {
                    setAlgoMode(m.id)
                    setStepIdx(0)
                  }}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium cursor-pointer ${
                    algoMode === m.id
                      ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40'
                      : 'bg-slate-800 text-slate-300'
                  }`}
                >
                  {m.label}
                </button>
              ))}
            </div>

            <div className="flex items-center gap-2">
              {algoMode === 'binary' && (
                <label className="text-xs text-slate-400 flex items-center gap-1.5">
                  Target:
                  <input
                    type="number"
                    value={searchTarget}
                    onChange={(e) => {
                      setSearchTarget(Number(e.target.value))
                      setStepIdx(0)
                    }}
                    className="w-16 px-2 py-1 rounded bg-slate-950 border border-slate-700 text-white text-xs"
                  />
                </label>
              )}
              <button
                onClick={() => {
                  setRawArr(Array.from({ length: 6 }, () => Math.floor(Math.random() * 85 + 5)))
                  setStepIdx(0)
                }}
                className="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 cursor-pointer"
              >
                Randomize Array
              </button>
            </div>
          </div>

          <div className="flex flex-wrap justify-center gap-3 py-6">
            {curStep.arr.map((val, idx) => {
              const isActive = curStep.active?.includes(idx)
              const isMid = curStep.mid === idx
              const inRange =
                algoMode === 'binary' &&
                curStep.low !== undefined &&
                idx >= curStep.low &&
                idx <= curStep.high
              return (
                <div key={idx} className="flex flex-col items-center gap-2">
                  <div
                    className={`w-16 h-16 rounded-xl flex items-center justify-center text-lg font-bold border-2 transition ${
                      curStep.found && isMid
                        ? 'bg-emerald-500/25 border-emerald-400 text-emerald-200'
                        : isMid || isActive
                        ? 'bg-amber-500/20 border-amber-400 text-amber-200'
                        : inRange
                        ? 'bg-cyan-500/10 border-cyan-500/40 text-cyan-200'
                        : 'bg-slate-950 border-slate-700 text-slate-300'
                    }`}
                  >
                    {val}
                  </div>
                  <span className="text-[11px] font-mono text-slate-500">[{idx}]</span>
                  {algoMode === 'binary' && (
                    <div className="text-[10px] font-mono text-cyan-400 h-4">
                      {[
                        curStep.low === idx ? 'L' : '',
                        curStep.mid === idx ? 'M' : '',
                        curStep.high === idx ? 'H' : '',
                      ]
                        .filter(Boolean)
                        .join('/')}
                    </div>
                  )}
                </div>
              )
            })}
          </div>

          <div className="p-4 rounded-xl bg-slate-950 border border-slate-800 text-sm text-emerald-300 font-mono text-center">
            {curStep.msg}
          </div>

          <div className="flex items-center justify-center gap-3">
            <button
              onClick={() => setStepIdx(0)}
              className="px-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-300 inline-flex items-center gap-1 cursor-pointer"
            >
              <RotateCcw className="w-3.5 h-3.5" /> Reset
            </button>
            <button
              onClick={() => setStepIdx((s) => Math.max(0, s - 1))}
              disabled={stepIdx === 0}
              className="px-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 disabled:opacity-40 text-xs text-white inline-flex items-center gap-1 cursor-pointer"
            >
              <ChevronLeft className="w-4 h-4" /> Prev
            </button>
            <span className="text-xs text-slate-400 font-mono">
              Step {stepIdx + 1} / {sortSteps.length}
            </span>
            <button
              onClick={() => setStepIdx((s) => Math.min(sortSteps.length - 1, s + 1))}
              disabled={stepIdx >= sortSteps.length - 1}
              className="px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 disabled:opacity-40 text-xs text-slate-950 font-semibold inline-flex items-center gap-1 cursor-pointer"
            >
              Next <ChevronRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      )}

      {/* LAB 2: CIRCULAR QUEUE */}
      {lab === 'queue' && (
        <div className="rounded-2xl bg-slate-900 border border-slate-800 p-6 space-y-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="flex items-center gap-2">
              <input
                value={qInput}
                onChange={(e) => setQInput(e.target.value)}
                placeholder="Item value"
                className="px-3 py-1.5 rounded-lg bg-slate-950 border border-slate-700 text-xs text-white w-32"
              />
              <button
                onClick={handleEnqueue}
                className="px-4 py-1.5 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-semibold text-xs cursor-pointer"
              >
                Enqueue()
              </button>
              <button
                onClick={handleDequeue}
                className="px-4 py-1.5 rounded-lg bg-amber-500 hover:bg-amber-400 text-slate-950 font-semibold text-xs cursor-pointer"
              >
                Dequeue()
              </button>
            </div>
            <div className="flex gap-4 text-xs font-mono">
              <span className="text-cyan-300">HeadPointer: {headPtr}</span>
              <span className="text-emerald-300">TailPointer: {tailPtr}</span>
              <span className="text-amber-300">NumberItems: {numItems}/6</span>
            </div>
          </div>

          <div className="grid grid-cols-6 gap-3 py-4">
            {qArr.map((val, idx) => (
              <div key={idx} className="flex flex-col items-center gap-2">
                <div
                  className={`w-full h-16 rounded-xl border-2 flex items-center justify-center font-mono text-xs font-bold ${
                    idx === headPtr && idx === tailPtr
                      ? 'border-purple-400 bg-purple-500/15 text-purple-200'
                      : idx === headPtr
                      ? 'border-cyan-400 bg-cyan-500/15 text-cyan-200'
                      : idx === tailPtr
                      ? 'border-emerald-400 bg-emerald-500/15 text-emerald-200'
                      : 'border-slate-800 bg-slate-950 text-slate-300'
                  }`}
                >
                  {val || <span className="text-slate-600">""</span>}
                </div>
                <span className="text-[11px] font-mono text-slate-500">[{idx}]</span>
                <div className="text-[10px] font-mono h-4">
                  {idx === headPtr && <span className="text-cyan-400 mr-1">HEAD</span>}
                  {idx === tailPtr && <span className="text-emerald-400">TAIL</span>}
                </div>
              </div>
            ))}
          </div>

          <div className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-cyan-300">
            {qLog}
          </div>
        </div>
      )}

      {/* LAB 3: ARRAY LINKED LIST */}
      {lab === 'linked-list' && (
        <div className="rounded-2xl bg-slate-900 border border-slate-800 p-6 space-y-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="flex items-center gap-2">
              <input
                type="number"
                value={llVal}
                onChange={(e) => setLlVal(e.target.value)}
                className="w-24 px-3 py-1.5 rounded-lg bg-slate-950 border border-slate-700 text-xs text-white"
              />
              <button
                onClick={handleLLInsert}
                className="px-3.5 py-1.5 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-semibold text-xs cursor-pointer"
              >
                InsertOrdered()
              </button>
              <button
                onClick={handleLLDelete}
                className="px-3.5 py-1.5 rounded-lg bg-rose-500 hover:bg-rose-400 text-white font-semibold text-xs cursor-pointer"
              >
                DeleteNode()
              </button>
              <button
                onClick={() => {
                  setLlNodes(initLL())
                  setStartPtr(-1)
                  setEmptyPtr(0)
                  setLlLog('Reset Linked List.')
                }}
                className="px-3 py-1.5 rounded-lg bg-slate-800 text-xs text-slate-300 cursor-pointer"
              >
                Reset
              </button>
            </div>
            <div className="flex gap-4 text-xs font-mono">
              <span className="text-emerald-300">StartPointer = {startPtr}</span>
              <span className="text-amber-300">EmptyList = {emptyPtr}</span>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-2 p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono">
            <span className="text-slate-400 mr-1">Logical Chain:</span>
            {llChain.length === 0 ? (
              <span className="text-slate-500">Empty (-1)</span>
            ) : (
              llChain.map((item, i) => (
                <React.Fragment key={item.idx}>
                  <span className="px-2.5 py-1 rounded bg-emerald-500/20 border border-emerald-500/40 text-emerald-200">
                    [{item.idx}] {item.data}
                  </span>
                  {i < llChain.length - 1 && <ArrowRight className="w-3.5 h-3.5 text-slate-500" />}
                </React.Fragment>
              ))
            )}
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-2.5">
            {llNodes.map((n, idx) => (
              <div
                key={idx}
                className={`rounded-xl p-3 border text-center font-mono text-xs space-y-1 ${
                  idx === startPtr
                    ? 'border-emerald-400 bg-emerald-500/10'
                    : idx === emptyPtr
                    ? 'border-amber-400 bg-amber-500/10'
                    : 'border-slate-800 bg-slate-950'
                }`}
              >
                <div className="text-[10px] text-slate-500">Index [{idx}]</div>
                <div className="text-sm font-bold text-white">Data: {n.Data}</div>
                <div className="text-cyan-300">Next: {n.NextNode}</div>
              </div>
            ))}
          </div>

          <div className="p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-emerald-300">
            {llLog}
          </div>
        </div>
      )}

      {/* LAB 4: RECURSION CALL STACK */}
      {lab === 'recursion' && (
        <div className="rounded-2xl bg-slate-900 border border-slate-800 p-6 space-y-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="flex gap-2">
              <button
                onClick={() => {
                  setRecMode('unknown')
                  setRecStep(0)
                }}
                className={`px-3 py-1.5 rounded-lg text-xs font-medium cursor-pointer ${
                  recMode === 'unknown'
                    ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40'
                    : 'bg-slate-800 text-slate-300'
                }`}
              >
                Unknown(X, Y) [9618 Classic]
              </button>
              <button
                onClick={() => {
                  setRecMode('fact')
                  setRecX(5)
                  setRecStep(0)
                }}
                className={`px-3 py-1.5 rounded-lg text-xs font-medium cursor-pointer ${
                  recMode === 'fact'
                    ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40'
                    : 'bg-slate-800 text-slate-300'
                }`}
              >
                Factorial(N)
              </button>
            </div>

            <div className="flex items-center gap-3 text-xs">
              <label className="text-slate-400 flex items-center gap-1.5">
                {recMode === 'unknown' ? 'X:' : 'N:'}
                <input
                  type="number"
                  value={recX}
                  onChange={(e) => {
                    setRecX(Number(e.target.value))
                    setRecStep(0)
                  }}
                  className="w-16 px-2 py-1 rounded bg-slate-950 border border-slate-700 text-white"
                />
              </label>
              {recMode === 'unknown' && (
                <label className="text-slate-400 flex items-center gap-1.5">
                  Y:
                  <input
                    type="number"
                    value={recY}
                    onChange={(e) => {
                      setRecY(Number(e.target.value))
                      setRecStep(0)
                    }}
                    className="w-16 px-2 py-1 rounded bg-slate-950 border border-slate-700 text-white"
                  />
                </label>
              )}
            </div>
          </div>

          <div className="min-h-[200px] flex flex-col-reverse items-center justify-start gap-2 p-4 rounded-xl bg-slate-950 border border-slate-800">
            {curRec.stack.length === 0 ? (
              <div className="text-xs text-slate-500 my-auto">Call Stack Empty</div>
            ) : (
              curRec.stack.map((frame, i) => (
                <div
                  key={i}
                  className={`w-64 px-4 py-2.5 rounded-lg border text-center font-mono text-xs font-semibold ${
                    i === curRec.stack.length - 1
                      ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                      : 'bg-slate-900 border-slate-700 text-slate-300'
                  }`}
                >
                  Frame #{i + 1}: {frame}
                </div>
              ))
            )}
          </div>

          <div className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-emerald-300 text-center">
            {curRec.msg}
          </div>

          <div className="flex items-center justify-center gap-3">
            <button
              onClick={() => setRecStep((s) => Math.max(0, s - 1))}
              disabled={recStep === 0}
              className="px-3 py-2 rounded-lg bg-slate-800 disabled:opacity-40 text-xs text-white cursor-pointer"
            >
              Prev Frame
            </button>
            <span className="text-xs text-slate-400 font-mono">
              Step {recStep + 1} / {recFrames.length}
            </span>
            <button
              onClick={() => setRecStep((s) => Math.min(recFrames.length - 1, s + 1))}
              disabled={recStep >= recFrames.length - 1}
              className="px-3 py-2 rounded-lg bg-emerald-500 disabled:opacity-40 text-xs text-slate-950 font-semibold cursor-pointer"
            >
              Next Frame
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
