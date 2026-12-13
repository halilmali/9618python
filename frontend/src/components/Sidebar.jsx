import React from 'react'
import {
  BookOpen,
  CheckCircle2,
  Code2,
  Cpu,
  FileCode2,
  GraduationCap,
  LayoutDashboard,
  Layers,
  Terminal,
  Trophy,
} from 'lucide-react'

const TOPIC_ICONS = {
  foundations: Code2,
  'searching-sorting': Cpu,
  'linear-adts': Layers,
  'nonlinear-adts': Layers,
  recursion: Terminal,
  oop: BookOpen,
  'files-exceptions': FileCode2,
  'exam-technique': Trophy,
}

export default function Sidebar({
  topics,
  questions,
  progress,
  activeView,
  selectedTopicId,
  onSelectDashboard,
  onSelectTopic,
  onSelectVisualizer,
  onSelectMockExam,
  onOpenSandbox,
}) {
  const totalMarks = questions.reduce((acc, q) => acc + q.marks, 0)
  const earnedMarks = questions.reduce(
    (acc, q) => acc + (progress[q.id]?.earnedMarks || 0),
    0
  )
  const solvedCount = questions.filter((q) => progress[q.id]?.allPassed).length
  const pct = totalMarks > 0 ? Math.round((earnedMarks / totalMarks) * 100) : 0

  return (
    <aside className="w-72 shrink-0 bg-slate-900/95 border-r border-slate-800 flex flex-col h-full select-none">
      {/* Brand Header */}
      <div className="p-4 border-b border-slate-800">
        <div className="flex items-center gap-2.5">
          <div className="w-9 h-9 rounded-lg bg-emerald-500/15 border border-emerald-500/40 flex items-center justify-center text-emerald-400">
            <GraduationCap className="w-5 h-5" />
          </div>
          <div>
            <div className="text-sm font-bold text-white tracking-tight">
              Cambridge 9618
            </div>
            <div className="text-xs text-emerald-400 font-medium">
              Paper 4 Python Studio
            </div>
          </div>
        </div>

        {/* Mastery Progress Bar */}
        <div className="mt-4 bg-slate-950/70 rounded-lg p-2.5 border border-slate-800">
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-slate-400">Total Mastery</span>
            <span className="text-emerald-300 font-semibold">
              {earnedMarks}/{totalMarks} marks ({pct}%)
            </span>
          </div>
          <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-emerald-500 to-cyan-400 transition-all duration-300"
              style={{ width: `${pct}%` }}
            />
          </div>
          <div className="text-[11px] text-slate-500 mt-1.5">
            {solvedCount} of {questions.length} practical tasks passed
          </div>
        </div>
      </div>

      {/* Main Nav */}
      <div className="flex-1 overflow-y-auto p-3 space-y-5">
        <div className="space-y-1">
          <div className="px-2 text-[11px] font-semibold uppercase tracking-wider text-slate-500 mb-1">
            Workspace
          </div>
          <button
            onClick={onSelectDashboard}
            className={`w-full flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition ${
              activeView === 'dashboard'
                ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                : 'text-slate-300 hover:bg-slate-800/70'
            }`}
          >
            <LayoutDashboard className="w-4 h-4" />
            Syllabus Overview
          </button>

          <button
            onClick={onSelectVisualizer}
            className={`w-full flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition ${
              activeView === 'visualizer'
                ? 'bg-cyan-500/15 text-cyan-300 border border-cyan-500/30'
                : 'text-slate-300 hover:bg-slate-800/70'
            }`}
          >
            <Cpu className="w-4 h-4" />
            Algorithm & ADT Lab
          </button>

          <button
            onClick={onSelectMockExam}
            className={`w-full flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition ${
              activeView === 'mock'
                ? 'bg-amber-500/15 text-amber-300 border border-amber-500/30'
                : 'text-slate-300 hover:bg-slate-800/70'
            }`}
          >
            <Trophy className="w-4 h-4" />
            <span>75-Mark Mock Exam</span>
            <span className="ml-auto text-[10px] px-1.5 py-0.5 rounded bg-amber-500/20 text-amber-300">
              P4
            </span>
          </button>

          <button
            onClick={onOpenSandbox}
            className={`w-full flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition ${
              activeView === 'sandbox'
                ? 'bg-indigo-500/15 text-indigo-300 border border-indigo-500/30'
                : 'text-slate-300 hover:bg-slate-800/70'
            }`}
          >
            <Terminal className="w-4 h-4" />
            Free Python Sandbox
          </button>
        </div>

        {/* Topics List */}
        <div className="space-y-1">
          <div className="px-2 text-[11px] font-semibold uppercase tracking-wider text-slate-500 mb-1">
            9618 Syllabus Units
          </div>
          {topics.map((topic) => {
            const Icon = TOPIC_ICONS[topic.id] || BookOpen
            const topicQs = questions.filter(
              (q) => q.topicId === topic.id && !q.isMockExam
            )
            const topicSolved = topicQs.filter(
              (q) => progress[q.id]?.allPassed
            ).length
            const isSelected =
              (activeView === 'topic' || activeView === 'practice') &&
              selectedTopicId === topic.id

            return (
              <button
                key={topic.id}
                onClick={() => onSelectTopic(topic.id)}
                className={`w-full text-left flex items-start gap-2.5 px-3 py-2 rounded-lg transition ${
                  isSelected
                    ? 'bg-slate-800 text-white border border-slate-700'
                    : 'text-slate-300 hover:bg-slate-800/60'
                }`}
              >
                <Icon className="w-4 h-4 mt-0.5 shrink-0 text-emerald-400" />
                <div className="min-w-0 flex-1">
                  <div className="text-[10px] font-semibold uppercase tracking-wider text-slate-400">
                    {topic.code}
                  </div>
                  <div className="text-xs font-medium leading-snug truncate">
                    {topic.title}
                  </div>
                </div>
                {topicQs.length > 0 && (
                  <span
                    className={`text-[10px] px-1.5 py-0.5 rounded-full shrink-0 mt-1 flex items-center gap-0.5 ${
                      topicSolved === topicQs.length
                        ? 'bg-emerald-500/20 text-emerald-300'
                        : 'bg-slate-800 text-slate-400'
                    }`}
                  >
                    {topicSolved === topicQs.length && (
                      <CheckCircle2 className="w-3 h-3" />
                    )}
                    {topicSolved}/{topicQs.length}
                  </span>
                )}
              </button>
            )
          })}
        </div>
      </div>

      {/* Footer note */}
      <div className="p-3 border-t border-slate-800 text-[11px] text-slate-500 flex items-center justify-between">
        <span>Python 3 Console Mode</span>
        <span className="text-emerald-400/80 font-mono">9618/04</span>
      </div>
    </aside>
  )
}
