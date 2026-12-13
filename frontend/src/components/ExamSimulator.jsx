import React, { useEffect, useState } from 'react'
import { CheckCircle2, Clock, Download, Pause, Play, RotateCcw, Trophy } from 'lucide-react'
import PracticeIDE from './PracticeIDE'

export default function ExamSimulator({
  mockQuestions,
  savedCodeMap,
  progress,
  onSaveCode,
  onGraded,
}) {
  const [activeIdx, setActiveIdx] = useState(0)
  const [secondsLeft, setSecondsLeft] = useState(150 * 60) // 2h 30m
  const [timerRunning, setTimerRunning] = useState(false)

  useEffect(() => {
    if (!timerRunning) return
    const id = setInterval(() => {
      setSecondsLeft((s) => (s > 0 ? s - 1 : 0))
    }, 1000)
    return () => clearInterval(id)
  }, [timerRunning])

  const formatTime = (sec) => {
    const h = Math.floor(sec / 3600)
    const m = Math.floor((sec % 3600) / 60)
    const s = sec % 60
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
  }

  const totalEarned = mockQuestions.reduce(
    (sum, q) => sum + (progress[q.id]?.earnedMarks || 0),
    0
  )
  const totalMarks = mockQuestions.reduce((sum, q) => sum + q.marks, 0)

  const handleExportEvidenceDoc = () => {
    const sections = mockQuestions.map((q, idx) => {
      const code = savedCodeMap[q.id] ?? q.starterCode
      const p = progress[q.id]
      const scoreLine = p ? `${p.earnedMarks}/${q.marks} marks` : 'Not yet graded'
      return (
        `# Question ${idx + 1}: ${q.title} (${scoreLine})\n\n` +
        `## Python Source Code\n\`\`\`python\n${code}\n\`\`\`\n`
      )
    })
    const md =
      `# Cambridge International AS & A Level Computer Science (9618)\n` +
      `## Paper 4 Evidence Document — Mock Exam (${totalEarned}/${totalMarks} marks)\n\n` +
      sections.join('\n---\n\n')

    const blob = new Blob([md], { type: 'text/markdown;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = '9618_Paper4_Evidence_Document.md'
    a.click()
    URL.revokeObjectURL(url)
  }

  const currentQ = mockQuestions[activeIdx]
  if (!currentQ) return null

  return (
    <div className="flex flex-col h-full">
      {/* Exam Header Bar */}
      <div className="px-4 py-2.5 bg-slate-900 border-b border-amber-500/30 flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3">
          <span className="inline-flex items-center gap-1.5 text-xs font-bold text-amber-300">
            <Trophy className="w-4 h-4" />
            9618/04 Mock Paper
          </span>

          <div className="flex items-center gap-1.5">
            {mockQuestions.map((mq, idx) => {
              const p = progress[mq.id]
              return (
                <button
                  key={mq.id}
                  onClick={() => setActiveIdx(idx)}
                  className={`px-3 py-1 rounded-lg text-xs font-semibold cursor-pointer inline-flex items-center gap-1.5 transition ${
                    activeIdx === idx
                      ? 'bg-amber-400 text-slate-950'
                      : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                  }`}
                >
                  {p?.allPassed && <CheckCircle2 className="w-3.5 h-3.5" />}
                  Q{idx + 1} ({p ? `${p.earnedMarks}/` : ''}{mq.marks}m)
                </button>
              )
            })}
          </div>
        </div>

        <div className="flex items-center gap-3">
          <div className="px-3 py-1 rounded-lg bg-slate-950 border border-slate-800 text-xs font-mono text-emerald-300">
            Total: {totalEarned} / {totalMarks}
          </div>

          <div className="flex items-center gap-1.5 px-3 py-1 rounded-lg bg-slate-950 border border-slate-800 text-xs font-mono text-amber-300">
            <Clock className="w-3.5 h-3.5" />
            <span>{formatTime(secondsLeft)}</span>
            <button
              onClick={() => setTimerRunning((r) => !r)}
              className="ml-1 text-slate-300 hover:text-white cursor-pointer"
              title={timerRunning ? 'Pause timer' : 'Start 2h 30m exam timer'}
            >
              {timerRunning ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
            </button>
            <button
              onClick={() => {
                setTimerRunning(false)
                setSecondsLeft(150 * 60)
              }}
              className="text-slate-400 hover:text-white cursor-pointer"
              title="Reset timer"
            >
              <RotateCcw className="w-3.5 h-3.5" />
            </button>
          </div>

          <button
            onClick={handleExportEvidenceDoc}
            className="px-3 py-1.5 rounded-lg bg-amber-500/20 hover:bg-amber-500/30 border border-amber-500/40 text-amber-200 text-xs font-semibold inline-flex items-center gap-1.5 cursor-pointer"
          >
            <Download className="w-3.5 h-3.5" />
            Export Evidence Doc
          </button>
        </div>
      </div>

      {/* Embedded Practice IDE for selected Mock Exam question */}
      <div className="flex-1 min-h-0">
        <PracticeIDE
          question={currentQ}
          savedCode={savedCodeMap[currentQ.id]}
          onSaveCode={onSaveCode}
          onGraded={onGraded}
          onBack={null}
        />
      </div>
    </div>
  )
}
