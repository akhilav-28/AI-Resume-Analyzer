import { useState } from 'react'
import remarkGfm from 'remark-gfm'
import './App.css'

const API_URL = 'http://127.0.0.1:8000'

function DataDisplay({ data }) {
  if (data === null || data === undefined) return <p>Not available.</p>

  if (typeof data === 'string' || typeof data === 'number' || typeof data === 'boolean') {
    return <p>{String(data)}</p>
  }

  if (Array.isArray(data)) {
    if (data.length === 0) return <p>None available.</p>
    return (
      <div className="data-list">
        {data.map((item, index) => (
          <div className="data-item" key={index}>
            {typeof item === 'object' && item !== null
              ? <DataDisplay data={item} />
              : <p>{String(item)}</p>}
          </div>
        ))}
      </div>
    )
  }

  return (
    <div className="data-object">
      {Object.entries(data).map(([key, value]) => (
        <div className="data-field" key={key}>
          <strong>{key.replaceAll('_', ' ')}</strong>
          <DataDisplay data={value} />
        </div>
      ))}
    </div>
  )
}

function SemanticComparison({ data }) {
  if (!data) return <p>Semantic comparison unavailable.</p>

  const matched = data.matched_skills || []
  const unmatchedJob = data.unmatched_job_skills || []
  const unmatchedResume = data.unmatched_resume_skills || []

  return (
    <div className="semantic-panel">
      <div className="semantic-summary">
        <div>
          <strong>{matched.length}</strong>
          <span>Similar skills found</span>
        </div>
        <div>
          <strong>{unmatchedJob.length}</strong>
          <span>Job skills not matched</span>
        </div>
      </div>

      <div className="semantic-table">
        <div className="semantic-table-header">
          <span>RESUME SKILL</span>
          <span>JOB REQUIREMENT</span>
          <span>SIMILARITY</span>
        </div>

        {matched.length > 0 ? matched.map((item, index) => {
          const similarity = Number(item.similarity)
          const percentage = Number.isFinite(similarity)
            ? `${Math.round(similarity <= 1 ? similarity * 100 : similarity)}%`
            : 'N/A'

          return (
            <div className="semantic-row" key={index}>
              <span className="semantic-skill">
                <span className="semantic-check">✓</span>
                {item.resume_skill}
              </span>
              <span className="semantic-job-skill">
                {item.job_skill}
              </span>
              <span className="similarity-score">{percentage}</span>
            </div>
          )
        }) : <p className="semantic-empty">No semantic matches found.</p>}
      </div>

      <div className="semantic-unmatched">
        <h4>Skills to improve</h4>
        <div className="skill-list">
          {unmatchedJob.length > 0
            ? unmatchedJob.map(skill => (
                <span className="skill-badge missing" key={skill}>{skill}</span>
              ))
            : <span className="semantic-success">All identified job skills matched.</span>}
        </div>
      </div>

      {unmatchedResume.length > 0 && (
        <div className="semantic-unmatched">
          <h4>Additional resume skills</h4>
          <div className="skill-list">
            {unmatchedResume.map(skill => (
              <span className="skill-badge matched" key={skill}>{skill}</span>
            ))}
          </div>
        </div>
      )}

      <p className="semantic-note">
        Similarity scores indicate text embedding similarity, not proof of equivalent expertise.
      </p>
    </div>
  )
}

function SkillCard({ title, score, matched, missing }) {
  return (
    <article className="result-card">
      <h3>{title}</h3>
      <div className="skill-score">{score ?? 0}%</div>
      <div className="skill-list">
        {(matched || []).map(skill => (
          <span className="skill-badge matched" key={skill}>✓ {skill}</span>
        ))}
        {(missing || []).map(skill => (
          <span className="skill-badge missing" key={skill}>✕ {skill}</span>
        ))}
      </div>
      <p className="legend">Green: matched · Red: missing</p>
    </article>
  )
}

function App() {
  const [file, setFile] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const [includeAI, setIncludeAI] = useState(true)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState(null)

  async function handleAnalyze() {
    if (!file || !jobDescription.trim()) {
      setError('Please upload your PDF resume and enter a job description.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    const formData = new FormData()
    formData.append('file', file)
    formData.append('job_description', jobDescription)
    formData.append('include_ai', String(includeAI))

    try {
      const response = await fetch(`${API_URL}/analyze-resume`, {
        method: 'POST',
        body: formData
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Resume analysis failed.')
      }

      setResult(data.analysis)
    } catch (err) {
      setError(err.message || 'Unable to connect to the backend.')
    } finally {
      setLoading(false)
    }
  }

  const matching = result?.matching_results || {}
  const resume = result?.resume_information || {}

  return (
    <div className="app">
      <nav className="navbar">
        <a className="brand" href="#">Resume<span>IQ</span></a>
        <div className="nav-links">
          <a href="#features">Features</a>
          <a href="#analyzer">Analyzer</a>
          <a href="#about">About</a>
        </div>
        <a className="nav-button" href="#analyzer">Get Started →</a>
      </nav>

      <main>
        <section className="hero">
          <div className="eyebrow">✦ AI-POWERED CAREER ASSISTANT</div>
          <h1>Your next opportunity starts with a <span>better resume.</span></h1>
          <p>
            Analyze your resume against job descriptions, discover missing skills,
            receive AI recommendations and prepare for interviews.
          </p>
          <a className="primary-button" href="#analyzer">Analyze My Resume →</a>
        </section>

        <section className="features" id="features">
          <h2>Everything you need to stand out.</h2>
          <div className="feature-grid">
            <article className="feature-card">
              <div className="feature-icon">◈</div>
              <h3>Resume Matching</h3>
              <p>Understand how your skills match a job description.</p>
            </article>
            <article className="feature-card">
              <div className="feature-icon">✦</div>
              <h3>AI Recommendations</h3>
              <p>Get intelligent suggestions to improve your resume.</p>
            </article>
            <article className="feature-card">
              <div className="feature-icon">▤</div>
              <h3>Interview Preparation</h3>
              <p>Prepare with role-specific interview questions.</p>
            </article>
          </div>
        </section>

        <section className="analyzer-section" id="analyzer">
          <div className="section-heading">
            <span className="eyebrow">START YOUR ANALYSIS</span>
            <h2>Let's analyze your resume.</h2>
            <p>Upload your PDF and paste the job description.</p>
          </div>

          <div className="analyzer-card">
            <div className="form-group">
              <label>01. Upload your resume</label>
              <label className="upload-box">
                <input
                  type="file"
                  accept=".pdf,application/pdf"
                  onChange={event => {
                    setFile(event.target.files?.[0] || null)
                    setResult(null)
                    setError('')
                  }}
                />
                <span className="upload-icon">↑</span>
                <strong>{file ? file.name : 'Choose your PDF resume'}</strong>
                <small>Click to browse · PDF format only</small>
              </label>
            </div>

            <div className="form-group">
              <label>02. Job description</label>
              <textarea
                rows="10"
                value={jobDescription}
                onChange={event => {
                  setJobDescription(event.target.value)
                  setResult(null)
                  setError('')
                }}
                placeholder="Paste the job title, required skills, preferred skills, qualifications and responsibilities..."
              />
              <small className="character-count">{jobDescription.length} characters</small>
            </div>

            <label className="ai-toggle">
              <input
                type="checkbox"
                checked={includeAI}
                onChange={event => setIncludeAI(event.target.checked)}
              />
              <span>
                <strong>Enable Gemini AI features</strong>
                <small>Generate recommendations and interview questions. This sends resume text and the job description to the configured Gemini API.</small>
              </span>
            </label>

            {error && <div className="error-message">{error}</div>}

            <button className="analyze-button" onClick={handleAnalyze} disabled={loading}>
              {loading ? 'Analyzing your resume...' : '✦ Analyze My Resume →'}
            </button>

            {loading && <p className="loading-note">Please wait. AI analysis may take a little longer.</p>}
          </div>
        </section>

        {result && (
          <section className="results-section" id="results">
            <div className="results-header">
              <span className="eyebrow">ANALYSIS COMPLETE</span>
              <h2>Your Resume Analysis</h2>
              <p>Analysis results for {file?.name}</p>
            </div>

            <div className="result-score-card">
              <div className="score-number">
                {matching.overall_match_score ?? 0}%
              </div>
              <div>
                <h3>Overall Match Score</h3>
                <p>Skill coverage score, not a hiring probability.</p>
              </div>
            </div>

            <div className="result-grid">
              <SkillCard
                title="Required Skills"
                score={matching.required_skill_score}
                matched={matching.matched_required_skills}
                missing={matching.missing_required_skills}
              />
              <SkillCard
                title="Preferred Skills"
                score={matching.preferred_skill_score}
                matched={matching.matched_preferred_skills}
                missing={matching.missing_preferred_skills}
              />
            </div>

            <article className="result-card information-card">
              <h3>Resume Information</h3>
              <p><strong>Name:</strong> {resume.name || 'Not identified'}</p>
              <p><strong>Job title:</strong> {resume.job_title || 'Not identified'}</p>
              <p><strong>Education:</strong> {resume.education || 'Not identified'}</p>
            </article>

            <section className="dashboard-section">
              <div className="dashboard-heading">
                <span className="eyebrow">SKILL ANALYSIS</span>
                <h2>Resume Skill Breakdown</h2>
                <p>Explore the technical skills found in your resume and target job.</p>
              </div>
              <div className="result-grid">
                <article className="result-card category-card">
                  <span className="card-label">YOUR PROFILE</span>
                  <h3>Resume Skills</h3>
                  <DataDisplay data={result.resume_skill_categories} />
                </article>
                <article className="result-card category-card">
                  <span className="card-label">TARGET ROLE</span>
                  <h3>Job Requirements</h3>
                  <DataDisplay data={result.job_skill_categories} />
                </article>
              </div>
            </section>

            <article className="result-card information-card">
              <h3>Semantic Skill Comparison</h3>
              <SemanticComparison data={result.semantic_matching_results} />
            </article>

            <section className="dashboard-section ai-section">
              <div className="dashboard-heading">
                <span className="eyebrow">✦ POWERED BY GEMINI AI</span>
                <h2>AI Career Insights</h2>
                <p>Personalized guidance based on your resume and target role.</p>
              </div>

              {result.ai_recommendations ? (
                <article className="result-card ai-card">
                  <span className="card-label">RESUME IMPROVEMENT</span><h3>AI Resume Recommendations</h3>
                  <DataDisplay data={result.ai_recommendations} />
                </article>
              ) : (
                <article className="result-card">
                  <h3>AI Recommendations</h3>
                  <p>Not generated. Enable Gemini AI before analyzing to receive recommendations.</p>
                </article>
              )}

              {result.interview_questions ? (
                <article className="result-card ai-card">
                  <span className="card-label">CAREER PREPARATION</span><h3>Interview Preparation</h3>
                  <DataDisplay data={result.interview_questions} />
                </article>
              ) : (
                <article className="result-card">
                  <h3>Interview Questions</h3>
                  <p>Not generated. Enable Gemini AI before analyzing to receive interview questions.</p>
                </article>
              )}
            </section>

            <button className="secondary-button" onClick={() => {
              setResult(null)
              document.getElementById('analyzer')?.scrollIntoView({ behavior: 'smooth' })
            }}>
              Analyze Another Resume
            </button>
          </section>
        )}
      </main>

      <footer id="about">
        <a className="brand" href="#">Resume<span>IQ</span></a>
        <p>Build a stronger resume. Move forward with confidence.</p>
        <small>© 2026 ResumeIQ · AI-powered career assistant</small>
      </footer>
    </div>
  )
}

export default App





