import React, { useEffect, useMemo, useState } from 'react'
import { Loader2 } from 'lucide-react'
import Sidebar from './components/Sidebar'
import Dashboard from './components/Dashboard'
import TopicLesson from './components/TopicLesson'
import PracticeIDE from './components/PracticeIDE'
import VisualizerLab from './components/VisualizerLab'
import ExamSimulator from './components/ExamSimulator'
import { loadCurriculum } from './utils/pythonRunner'

const PROGRESS_KEY = 'cie9618_p4_progress_v1'
const CODE_KEY = 'cie9618_p4_code_v1'

export default function App() {
  const [topics, setTopics] = useState([])
  const [questions, setQuestions] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const [activeView, setActiveView] = useState('dashboard') // dashboard | topic | practice | visualizer | mock | sandbox
  const [selectedTopicId, setSelectedTopicId] = useState('foundations')
  const [selectedQuestionId, setSelectedQuestionId] = useState(null)
  const [sandboxCode, setSandboxCode] = useState('')

  const [progress, setProgress] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem(PROGRESS_KEY) || '{}')
    } catch {
      return {}
    }
  })

  const [savedCodeMap, setSavedCodeMap] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem(CODE_KEY) || '{}')
    } catch {
      return {}
    }
  })

  useEffect(() => {
    loadCurriculum()
      .then((data) => {
        setTopics(data.topics || [])
        setQuestions(data.questions || [])
        if (data.topics?.length) {
          setSelectedTopicId(data.topics[0].id)
        }
        setLoading(false)
      })
      .catch((err) => {
        setError(`Could not load 9618 curriculum: ${err.message}`)
        setLoading(false)
      })
  }, [])

  const handleSaveCode = (questionId, code) => {
    setSavedCodeMap((prev) => {
      const next = { ...prev, [questionId]: code }
      localStorage.setItem(CODE_KEY, JSON.stringify(next))
      return next
    })
  }

  const handleGraded = (questionId, gradeResult) => {
    setProgress((prev) => {
      const existing = prev[questionId]
      const bestEarned = Math.max(
        existing?.earnedMarks || 0,
        gradeResult.earnedMarks || 0
      )
      const next = {
        ...prev,
        [questionId]: {
          earnedMarks: bestEarned,
          totalMarks: gradeResult.totalMarks,
          allPassed: Boolean(existing?.allPassed || gradeResult.allPassed),
        },
      }
      localStorage.setItem(PROGRESS_KEY, JSON.stringify(next))
      return next
    })
  }

  const selectedTopic = useMemo(
    () => topics.find((t) => t.id === selectedTopicId) || topics[0],
    [topics, selectedTopicId]
  )

  const selectedQuestion = useMemo(
    () => questions.find((q) => q.id === selectedQuestionId) || null,
    [questions, selectedQuestionId]
  )

  const mockQuestions = useMemo(
    () =>
      questions
        .filter((q) => q.isMockExam)
        .sort((a, b) => (a.mockPaperOrder || 0) - (b.mockPaperOrder || 0)),
    [questions]
  )

  if (loading) {
    return (
      <div className="h-screen bg-slate-950 flex items-center justify-center text-emerald-400 gap-3">
        <Loader2 className="w-6 h-6 animate-spin" />
        <span className="text-sm font-medium">Loading Cambridge 9618 Paper 4 Studio...</span>
      </div>
    )
  }

  if (error) {
    return (
      <div className="h-screen bg-slate-950 flex items-center justify-center p-6">
        <div className="max-w-md rounded-xl bg-slate-900 border border-rose-500/40 p-6 space-y-2 text-center">
          <div className="text-rose-400 font-bold">Backend Connection Error</div>
          <p className="text-xs text-slate-300">{error}</p>
          <p className="text-xs text-slate-500">
            Make sure FastAPI is running (`python app.py`).
          </p>
        </div>
      </div>
    )
  }

  return (
    <div className="h-screen w-screen overflow-hidden flex bg-slate-950 text-slate-100">
      <Sidebar
        topics={topics}
        questions={questions}
        progress={progress}
        activeView={activeView}
        selectedTopicId={selectedTopicId}
        onSelectDashboard={() => setActiveView('dashboard')}
        onSelectTopic={(id) => {
          setSelectedTopicId(id)
          setActiveView('topic')
        }}
        onSelectVisualizer={() => setActiveView('visualizer')}
        onSelectMockExam={() => setActiveView('mock')}
        onOpenSandbox={() => {
          setSandboxCode('')
          setActiveView('sandbox')
        }}
      />

      <main className="flex-1 min-w-0 h-full overflow-y-auto">
        {activeView === 'dashboard' && (
          <Dashboard
            topics={topics}
            questions={questions}
            progress={progress}
            onSelectTopic={(id) => {
              setSelectedTopicId(id)
              setActiveView('topic')
            }}
            onStartQuestion={(qid) => {
              const q = questions.find((item) => item.id === qid)
              if (q) setSelectedTopicId(q.topicId)
              setSelectedQuestionId(qid)
              setActiveView('practice')
            }}
            onSelectVisualizer={() => setActiveView('visualizer')}
            onSelectMockExam={() => setActiveView('mock')}
          />
        )}

        {activeView === 'topic' && selectedTopic && (
          <TopicLesson
            topic={selectedTopic}
            questions={questions}
            progress={progress}
            onStartQuestion={(qid) => {
              setSelectedQuestionId(qid)
              setActiveView('practice')
            }}
            onRunSnippetInSandbox={(snippet) => {
              setSandboxCode(snippet)
              setActiveView('sandbox')
            }}
            onSelectMockExam={() => setActiveView('mock')}
          />
        )}

        {activeView === 'practice' && selectedQuestion && (
          <PracticeIDE
            question={selectedQuestion}
            savedCode={savedCodeMap[selectedQuestion.id]}
            onSaveCode={handleSaveCode}
            onGraded={handleGraded}
            onBack={() => setActiveView('topic')}
            backLabel="Back to Lesson"
          />
        )}

        {activeView === 'sandbox' && (
          <PracticeIDE
            question={null}
            initialSandboxCode={sandboxCode}
            onBack={() => setActiveView('topic')}
            backLabel="Back to Lesson"
          />
        )}

        {activeView === 'visualizer' && <VisualizerLab />}

        {activeView === 'mock' && (
          <ExamSimulator
            mockQuestions={mockQuestions}
            savedCodeMap={savedCodeMap}
            progress={progress}
            onSaveCode={handleSaveCode}
            onGraded={handleGraded}
          />
        )}
      </main>
    </div>
  )
}
