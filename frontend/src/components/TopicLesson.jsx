import React, { useState } from 'react'
import {
  ArrowRight,
  Check,
  CheckCircle2,
  Code2,
  Copy,
  Lightbulb,
  Play,
  Terminal,
  Trophy,
} from 'lucide-react'
import MarkdownText from './MarkdownText'

export default function TopicLesson({
  topic,
  questions,
  progress,
  onStartQuestion,
  onRunSnippetInSandbox,
  onSelectMockExam,
}) {
  const [copiedIdx, setCopiedIdx] = useState(null)
  const topicQs = questions.filter(
    (q) => q.topicId === topic.id && !q.isMockExam
  )

  const handleCopy = (code, idx) => {
    navigator.clipboard.writeText(code)
    setCopiedIdx(idx)
    setTimeout(() => setCopiedIdx(null), 1500)
  }

  return (
    <div className="p-6 lg:p-8 max-w-5xl mx-auto space-y-8">
      {/* Topic Header */}
      <div className="space-y-3 border-b border-slate-800 pb-6">
        <div className="flex flex-wrap items-center gap-2">
          <span className="px-2.5 py-1 rounded-md bg-emerald-500/15 border border-emerald-500/30 text-emerald-300 text-xs font-semibold">
            {topic.code}
          </span>
          <span className="px-2.5 py-1 rounded-md bg-slate-800 text-slate-300 text-xs">
            {topic.examWeight}
          </span>
          <span className="px-2.5 py-1 rounded-md bg-slate-800 text-slate-400 text-xs">
            ~{topic.estimatedMinutes} min study
          </span>
        </div>
        <h1 className="text-2xl lg:text-3xl font-bold text-white">{topic.title}</h1>
        <p className="text-slate-400 text-sm">{topic.subtitle}</p>

        {/* Objectives */}
        <div className="mt-4 rounded-xl bg-slate-900 border border-slate-800 p-4">
          <div className="text-xs font-semibold uppercase tracking-wider text-emerald-400 mb-2">
            Paper 4 Learning Objectives
          </div>
          <ul className="grid grid-cols-1 md:grid-cols-2 gap-2">
            {topic.learningObjectives.map((obj, idx) => (
              <li key={idx} className="flex items-start gap-2 text-xs text-slate-300">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                <span>{obj}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>

      {/* Lesson Sections */}
      <div className="space-y-8">
        {topic.sections.map((sec, idx) => (
          <section
            key={idx}
            className="rounded-2xl bg-slate-900/70 border border-slate-800 p-5 lg:p-6 space-y-4"
          >
            <h2 className="text-lg font-bold text-white">{sec.heading}</h2>
            <MarkdownText text={sec.body} className="text-sm" />

            {/* Side-by-Side Pseudocode vs Python */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 pt-1">
              {/* Pseudocode */}
              <div className="rounded-xl bg-slate-950 border border-slate-800 overflow-hidden flex flex-col">
                <div className="px-3.5 py-2 bg-slate-900 border-b border-slate-800 flex items-center justify-between">
                  <span className="text-xs font-semibold text-amber-300 flex items-center gap-1.5">
                    <Code2 className="w-3.5 h-3.5" /> Cambridge Pseudocode
                  </span>
                </div>
                <pre className="p-3.5 text-xs font-mono text-amber-100/90 overflow-x-auto leading-relaxed">
                  {sec.pseudocode}
                </pre>
              </div>

              {/* Python */}
              <div className="rounded-xl bg-slate-950 border border-emerald-500/25 overflow-hidden flex flex-col">
                <div className="px-3.5 py-2 bg-slate-900 border-b border-slate-800 flex items-center justify-between">
                  <span className="text-xs font-semibold text-emerald-300 flex items-center gap-1.5">
                    <Terminal className="w-3.5 h-3.5" /> Paper 4 Python 3
                  </span>
                  <div className="flex items-center gap-1.5">
                    <button
                      onClick={() => handleCopy(sec.python, idx)}
                      className="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-[11px] text-slate-300 inline-flex items-center gap-1 cursor-pointer"
                    >
                      {copiedIdx === idx ? (
                        <>
                          <Check className="w-3 h-3 text-emerald-400" /> Copied
                        </>
                      ) : (
                        <>
                          <Copy className="w-3 h-3" /> Copy
                        </>
                      )}
                    </button>
                    <button
                      onClick={() => onRunSnippetInSandbox(sec.python)}
                      className="px-2 py-1 rounded bg-emerald-500/20 hover:bg-emerald-500/30 text-[11px] text-emerald-300 inline-flex items-center gap-1 cursor-pointer"
                    >
                      <Play className="w-3 h-3 fill-current" /> Try in Sandbox
                    </button>
                  </div>
                </div>
                <pre className="p-3.5 text-xs font-mono text-emerald-200/95 overflow-x-auto leading-relaxed">
                  {sec.python}
                </pre>
              </div>
            </div>

            {/* Examiner Tip */}
            {sec.examinerTip && (
              <div className="rounded-xl bg-amber-500/10 border border-amber-500/30 p-3.5 flex items-start gap-3">
                <Lightbulb className="w-5 h-5 text-amber-300 shrink-0 mt-0.5" />
                <div className="text-xs text-amber-100/90 leading-relaxed">
                  <span className="font-bold text-amber-300 uppercase tracking-wide mr-1.5">
                    Examiner Report Tip:
                  </span>
                  <MarkdownText
                    text={sec.examinerTip}
                    className="inline text-xs text-amber-100/90 [&>p]:inline"
                  />
                </div>
              </div>
            )}
          </section>
        ))}
      </div>

      {/* Practical Questions for this Topic */}
      <div className="space-y-4 pt-2">
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Terminal className="w-5 h-5 text-emerald-400" />
          Practical Paper 4 Questions & Solutions
        </h2>

        {topicQs.length > 0 ? (
          <div className="grid grid-cols-1 gap-3">
            {topicQs.map((q) => {
              const p = progress[q.id]
              const passed = p?.allPassed
              return (
                <div
                  key={q.id}
                  onClick={() => onStartQuestion(q.id)}
                  className="rounded-xl bg-slate-900 hover:bg-slate-800/80 border border-slate-800 hover:border-emerald-500/40 p-4 cursor-pointer transition flex flex-col sm:flex-row sm:items-center justify-between gap-4"
                >
                  <div className="space-y-1">
                    <div className="flex items-center gap-2">
                      <span
                        className={`text-[11px] font-semibold px-2 py-0.5 rounded ${
                          q.difficulty === 'Foundation'
                            ? 'bg-cyan-500/15 text-cyan-300'
                            : q.difficulty === 'Intermediate'
                            ? 'bg-indigo-500/15 text-indigo-300'
                            : 'bg-amber-500/15 text-amber-300'
                        }`}
                      >
                        {q.difficulty}
                      </span>
                      <span className="text-xs text-slate-400">
                        [{q.marks} marks]
                      </span>
                      {Object.keys(q.files || {}).length > 0 && (
                        <span className="text-[11px] px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                          Includes Data File
                        </span>
                      )}
                    </div>
                    <h3 className="text-base font-semibold text-white">
                      {q.title}
                    </h3>
                  </div>

                  <div className="flex items-center gap-3 shrink-0">
                    {passed ? (
                      <span className="inline-flex items-center gap-1.5 text-xs font-semibold text-emerald-300 bg-emerald-500/15 px-3 py-1.5 rounded-lg border border-emerald-500/30">
                        <CheckCircle2 className="w-4 h-4" />
                        {p.earnedMarks}/{q.marks} Marks
                      </span>
                    ) : p ? (
                      <span className="text-xs text-amber-300 bg-amber-500/10 px-3 py-1.5 rounded-lg border border-amber-500/30">
                        {p.earnedMarks}/{q.marks} Marks
                      </span>
                    ) : null}
                    <span className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-emerald-500 text-slate-950 font-semibold text-xs">
                      Solve <ArrowRight className="w-3.5 h-3.5" />
                    </span>
                  </div>
                </div>
              )
            })}
          </div>
        ) : (
          <div className="rounded-xl bg-amber-500/10 border border-amber-500/30 p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="text-sm font-bold text-amber-300 flex items-center gap-2">
                <Trophy className="w-4 h-4" /> Ready for the Full 75-Mark Paper 4 Simulation?
              </div>
              <p className="text-xs text-slate-300">
                Apply these exam strategies in our 3-question timed Mock Paper 4 with automated grading and Evidence Document export.
              </p>
            </div>
            <button
              onClick={onSelectMockExam}
              className="px-4 py-2.5 rounded-lg bg-amber-400 hover:bg-amber-300 text-slate-950 font-semibold text-xs shrink-0 cursor-pointer"
            >
              Launch Mock Exam
            </button>
          </div>
        )}
      </div>
    </div>
  )
}
