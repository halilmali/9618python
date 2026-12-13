import React from 'react'
import {
  ArrowRight,
  Award,
  BookOpen,
  CheckCircle2,
  Clock,
  Cpu,
  FileText,
  Play,
  Trophy,
} from 'lucide-react'

export default function Dashboard({
  topics,
  questions,
  progress,
  onSelectTopic,
  onStartQuestion,
  onSelectVisualizer,
  onSelectMockExam,
}) {
  const nonMock = questions.filter((q) => !q.isMockExam)
  const mockQs = questions.filter((q) => q.isMockExam)

  const totalMarks = questions.reduce((s, q) => s + q.marks, 0)
  const earnedMarks = questions.reduce(
    (s, q) => s + (progress[q.id]?.earnedMarks || 0),
    0
  )
  const mockEarned = mockQs.reduce(
    (s, q) => s + (progress[q.id]?.earnedMarks || 0),
    0
  )

  const nextQuestion =
    nonMock.find((q) => !progress[q.id]?.allPassed) || nonMock[0]

  return (
    <div className="p-6 lg:p-8 max-w-6xl mx-auto space-y-8">
      {/* Hero Banner */}
      <div className="rounded-2xl bg-gradient-to-br from-slate-900 via-slate-900 to-emerald-950/40 border border-slate-800 p-6 lg:p-8 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div className="space-y-3 max-w-2xl">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-emerald-300 text-xs font-semibold">
            <Award className="w-3.5 h-3.5" />
            Cambridge International AS & A Level · Syllabus 9618 · Paper 4 Practical
          </div>
          <h1 className="text-2xl lg:text-3xl font-bold text-white tracking-tight">
            Master A Level Computer Science Programming in Python
          </h1>
          <p className="text-slate-300 text-sm leading-relaxed">
            Interactive lessons, side-by-side Pseudocode-to-Python guides, live algorithm visualizers,
            and {questions.length} auto-graded Paper 4 practical questions (including a full 75-mark Mock Exam)
            running on a real Python 3 file-enabled sandbox.
          </p>
        </div>

        <div className="flex flex-col sm:flex-row lg:flex-col gap-3 shrink-0">
          {nextQuestion && (
            <button
              onClick={() => onStartQuestion(nextQuestion.id)}
              className="inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-semibold text-sm transition cursor-pointer shadow-lg shadow-emerald-500/20"
            >
              <Play className="w-4 h-4 fill-current" />
              {earnedMarks > 0 ? 'Continue Next Task' : 'Start First Practical'}
            </button>
          )}
          <button
            onClick={onSelectMockExam}
            className="inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-amber-300 border border-amber-500/30 font-semibold text-sm transition cursor-pointer"
          >
            <Trophy className="w-4 h-4" />
            Attempt 75-Mark Mock Exam
          </button>
        </div>
      </div>

      {/* Stat Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="rounded-xl bg-slate-900 border border-slate-800 p-4">
          <div className="text-xs text-slate-400 font-medium">Total Practice Marks</div>
          <div className="text-2xl font-bold text-white mt-1">
            {earnedMarks} <span className="text-sm font-normal text-slate-500">/ {totalMarks}</span>
          </div>
          <div className="text-xs text-emerald-400 mt-1">Auto-graded via Cambridge criteria</div>
        </div>

        <div className="rounded-xl bg-slate-900 border border-slate-800 p-4">
          <div className="text-xs text-slate-400 font-medium">Mock Exam Score</div>
          <div className="text-2xl font-bold text-amber-300 mt-1">
            {mockEarned} <span className="text-sm font-normal text-slate-500">/ 75</span>
          </div>
          <div className="text-xs text-slate-400 mt-1">Paper 4 format · 2h 30m target</div>
        </div>

        <div className="rounded-xl bg-slate-900 border border-slate-800 p-4">
          <div className="text-xs text-slate-400 font-medium">Exam Format</div>
          <div className="text-2xl font-bold text-white mt-1 flex items-center gap-2">
            <Clock className="w-5 h-5 text-cyan-400" /> 2h 30m
          </div>
          <div className="text-xs text-slate-400 mt-1">25% of full A Level (9618)</div>
        </div>

        <div
          onClick={onSelectVisualizer}
          className="rounded-xl bg-slate-900 hover:bg-slate-800/80 border border-cyan-500/30 p-4 cursor-pointer transition group"
        >
          <div className="text-xs text-cyan-400 font-medium flex items-center justify-between">
            Interactive Lab
            <ArrowRight className="w-3.5 h-3.5 group-hover:translate-x-0.5 transition" />
          </div>
          <div className="text-lg font-bold text-white mt-1 flex items-center gap-2">
            <Cpu className="w-5 h-5 text-cyan-400" /> ADT Visualizers
          </div>
          <div className="text-xs text-slate-400 mt-1">
            Step through Sorts, Queues, Linked Lists & Recursion
          </div>
        </div>
      </div>

      {/* Syllabus Units Grid */}
      <div className="space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-lg font-bold text-white flex items-center gap-2">
            <BookOpen className="w-5 h-5 text-emerald-400" />
            Complete 9618 Paper 4 Curriculum
          </h2>
          <span className="text-xs text-slate-400">
            Click any unit for lessons + practical questions
          </span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {topics.map((topic) => {
            const topicQs = questions.filter(
              (q) => q.topicId === topic.id && !q.isMockExam
            )
            const topicMarks = topicQs.reduce((s, q) => s + q.marks, 0)
            const topicEarned = topicQs.reduce(
              (s, q) => s + (progress[q.id]?.earnedMarks || 0),
              0
            )
            const allDone =
              topicQs.length > 0 &&
              topicQs.every((q) => progress[q.id]?.allPassed)

            return (
              <div
                key={topic.id}
                onClick={() => onSelectTopic(topic.id)}
                className="rounded-xl bg-slate-900/90 hover:bg-slate-900 border border-slate-800 hover:border-emerald-500/40 p-5 cursor-pointer transition flex flex-col justify-between gap-4 group"
              >
                <div className="space-y-2">
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-[11px] font-semibold uppercase tracking-wider px-2 py-0.5 rounded bg-slate-800 text-emerald-300">
                      {topic.code}
                    </span>
                    <span className="text-[11px] text-slate-400">
                      {topic.examWeight}
                    </span>
                  </div>
                  <h3 className="text-base font-bold text-white group-hover:text-emerald-300 transition">
                    {topic.title}
                  </h3>
                  <p className="text-xs text-slate-400 leading-relaxed">
                    {topic.subtitle}
                  </p>
                </div>

                <div className="flex items-center justify-between pt-3 border-t border-slate-800/80 text-xs">
                  {topicQs.length > 0 ? (
                    <div className="flex items-center gap-2">
                      {allDone ? (
                        <span className="inline-flex items-center gap-1 text-emerald-400 font-medium">
                          <CheckCircle2 className="w-4 h-4" /> Completed ({topicEarned}/{topicMarks}m)
                        </span>
                      ) : (
                        <span className="text-slate-300">
                          {topicQs.length} Practical Tasks · {topicEarned}/{topicMarks} marks
                        </span>
                      )}
                    </div>
                  ) : (
                    <span className="text-amber-300 flex items-center gap-1">
                      <FileText className="w-3.5 h-3.5" /> Exam Strategy + Mock Paper
                    </span>
                  )}
                  <span className="text-emerald-400 font-medium inline-flex items-center gap-1">
                    Study <ArrowRight className="w-3.5 h-3.5 group-hover:translate-x-0.5 transition" />
                  </span>
                </div>
              </div>
            )
          })}
        </div>
      </div>
    </div>
  )
}
