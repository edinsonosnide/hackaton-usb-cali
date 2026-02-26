import { useMemo, useState } from 'react'
import type { FormEvent } from 'react'

type Workspace = {
  id: string
  name: string
  industry?: string
  timezone: string
}

type CampaignBrief = {
  id: string
  title: string
}

type ContentItem = {
  id: string
  primary_angle: string
  target_platform: 'ig_reel' | 'ig_post' | 'fb_post'
  execution_mode: 'ai_generated_asset' | 'human_production_guide'
  status: 'draft' | 'in_review' | 'approved' | 'ready_to_post' | 'rejected'
  caption_draft: string | null
}

type ContentPlan = {
  id: string
  week_start: string
  status: string
  content_items: ContentItem[]
}

type AgentRun = {
  id: string
  agent_name: string
  reasoning_summary: string | null
  status: string
  output_snapshot: Record<string, unknown>
}

const API_DEFAULT = 'http://localhost:8000/api/v1'

async function apiFetch<T>(
  path: string,
  options: RequestInit,
  base: string,
  workspaceId?: string,
): Promise<T> {
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(options.headers as Record<string, string>),
  }

  if (workspaceId) {
    headers['X-Workspace-Id'] = workspaceId
  }

  const res = await fetch(`${base}${path}`, { ...options, headers })
  if (!res.ok) {
    const text = await res.text()
    throw new Error(`${res.status}: ${text}`)
  }
  return res.json() as Promise<T>
}

function statusColor(status: ContentItem['status']) {
  switch (status) {
    case 'draft':
      return 'bg-slate-200 text-slate-700'
    case 'in_review':
      return 'bg-amber-200 text-amber-800'
    case 'approved':
      return 'bg-emerald-200 text-emerald-800'
    case 'ready_to_post':
      return 'bg-teal-200 text-teal-800'
    case 'rejected':
      return 'bg-rose-200 text-rose-800'
    default:
      return 'bg-slate-200 text-slate-700'
  }
}

export default function App() {
  const [apiBase, setApiBase] = useState(API_DEFAULT)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [notice, setNotice] = useState('')

  const [workspace, setWorkspace] = useState<Workspace | null>(null)
  const [brief, setBrief] = useState<CampaignBrief | null>(null)
  const [plan, setPlan] = useState<ContentPlan | null>(null)
  const [selectedItemId, setSelectedItemId] = useState<string>('')
  const [agentRuns, setAgentRuns] = useState<AgentRun[]>([])

  const [wsForm, setWsForm] = useState({ name: 'ContentForge Demo', industry: 'tech', timezone: 'UTC' })
  const [briefForm, setBriefForm] = useState({
    title: 'Spring launch',
    goal: 'Generate awareness for launch',
    audience: 'Small business owners',
    offer: 'New automation workflow',
    tone: 'direct',
    cta: 'Start free',
  })
  const [planForm, setPlanForm] = useState({
    week_start: '2026-03-02',
    targets: ['ig_reel', 'ig_post', 'fb_post'] as Array<'ig_reel' | 'ig_post' | 'fb_post'>,
    execution_mode: 'human_production_guide' as 'human_production_guide' | 'ai_generated_asset',
  })

  const canUseWorkspaceRoutes = !!workspace?.id

  const selectedItem = useMemo(
    () => plan?.content_items.find((item) => item.id === selectedItemId),
    [plan?.content_items, selectedItemId],
  )

  function clearMessages() {
    setError('')
    setNotice('')
  }

  async function createWorkspace(e: FormEvent) {
    e.preventDefault()
    clearMessages()
    setBusy(true)
    try {
      const created = await apiFetch<Workspace>(
        '/workspaces',
        { method: 'POST', body: JSON.stringify(wsForm) },
        apiBase,
      )
      setWorkspace(created)
      setNotice(`Workspace created: ${created.id}`)
    } catch (err) {
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  async function createBrief(e: FormEvent) {
    e.preventDefault()
    if (!workspace) return
    clearMessages()
    setBusy(true)
    try {
      const created = await apiFetch<CampaignBrief>(
        `/workspaces/${workspace.id}/campaign-briefs`,
        { method: 'POST', body: JSON.stringify({ ...briefForm, constraints: {} }) },
        apiBase,
        workspace.id,
      )
      setBrief(created)
      setNotice(`Campaign brief created: ${created.id}`)
    } catch (err) {
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  async function createPlan(e: FormEvent) {
    e.preventDefault()
    if (!workspace || !brief) return
    clearMessages()
    setBusy(true)

    try {
      const workflow = await apiFetch<{ content_plan_id: string }>(
        `/workspaces/${workspace.id}/content-plans`,
        {
          method: 'POST',
          body: JSON.stringify({
            campaign_brief_id: brief.id,
            week_start: planForm.week_start,
            targets: planForm.targets,
            execution_mode: planForm.execution_mode,
          }),
        },
        apiBase,
        workspace.id,
      )

      const planData = await apiFetch<ContentPlan>(
        `/workspaces/${workspace.id}/content-plans/${workflow.content_plan_id}`,
        { method: 'GET' },
        apiBase,
        workspace.id,
      )
      setPlan(planData)
      setSelectedItemId(planData.content_items[0]?.id ?? '')
      setNotice(`Plan loaded with ${planData.content_items.length} items`)
    } catch (err) {
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  async function refreshPlan() {
    if (!workspace || !plan) return
    const updated = await apiFetch<ContentPlan>(
      `/workspaces/${workspace.id}/content-plans/${plan.id}`,
      { method: 'GET' },
      apiBase,
      workspace.id,
    )
    setPlan(updated)
  }

  async function transitionItem(
    itemId: string,
    action: 'submit-review' | 'approve' | 'reject',
  ) {
    if (!workspace) return
    clearMessages()
    setBusy(true)
    try {
      let body: string | undefined
      if (action === 'reject') {
        const reason = window.prompt('Reject reason') ?? ''
        if (!reason.trim()) {
          setBusy(false)
          return
        }
        body = JSON.stringify({ reason })
      }

      await apiFetch(
        `/workspaces/${workspace.id}/content-items/${itemId}/${action}`,
        { method: 'POST', body },
        apiBase,
        workspace.id,
      )
      await refreshPlan()
      setNotice(`Transition executed: ${action}`)
    } catch (err) {
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  async function loadAgentRuns() {
    if (!workspace || !selectedItemId) return
    clearMessages()
    setBusy(true)
    try {
      const runs = await apiFetch<AgentRun[]>(
        `/workspaces/${workspace.id}/content-items/${selectedItemId}/agent-runs`,
        { method: 'GET' },
        apiBase,
        workspace.id,
      )
      setAgentRuns(runs)
      setNotice(`Loaded ${runs.length} agent runs`)
    } catch (err) {
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  return (
    <main className="mx-auto max-w-7xl px-4 py-6 sm:px-6">
      <header className="mb-6 rounded-2xl border border-black/10 bg-white/80 p-5 shadow-sm backdrop-blur">
        <h1 className="text-2xl font-semibold sm:text-3xl">ContentForge Day 5 UX Console</h1>
        <p className="mt-2 text-sm text-slate-600">
          Workspace -&gt; Brief -&gt; Plan -&gt; Review transitions -&gt; Agent trace
        </p>
        <div className="mt-4 flex flex-col gap-2 sm:flex-row sm:items-center">
          <label className="text-sm font-medium">API Base URL</label>
          <input
            value={apiBase}
            onChange={(e) => setApiBase(e.target.value)}
            className="w-full rounded-md border border-slate-300 bg-white px-3 py-2 text-sm sm:max-w-xl"
          />
        </div>
        {error && <p className="mt-3 rounded bg-rose-100 px-3 py-2 text-sm text-rose-800">{error}</p>}
        {notice && <p className="mt-3 rounded bg-emerald-100 px-3 py-2 text-sm text-emerald-800">{notice}</p>}
      </header>

      <section className="grid gap-4 lg:grid-cols-3">
        <form onSubmit={createWorkspace} className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
          <h2 className="text-lg font-semibold">1) Workspace</h2>
          <div className="mt-3 space-y-2">
            <input
              className="w-full rounded border px-3 py-2 text-sm"
              placeholder="Name"
              value={wsForm.name}
              onChange={(e) => setWsForm((v) => ({ ...v, name: e.target.value }))}
            />
            <input
              className="w-full rounded border px-3 py-2 text-sm"
              placeholder="Industry"
              value={wsForm.industry}
              onChange={(e) => setWsForm((v) => ({ ...v, industry: e.target.value }))}
            />
            <input
              className="w-full rounded border px-3 py-2 text-sm"
              placeholder="Timezone"
              value={wsForm.timezone}
              onChange={(e) => setWsForm((v) => ({ ...v, timezone: e.target.value }))}
            />
          </div>
          <button disabled={busy} className="mt-3 rounded bg-accent px-3 py-2 text-sm font-medium text-white">
            Create workspace
          </button>
          {workspace && <p className="mt-2 text-xs text-slate-600">Workspace ID: {workspace.id}</p>}
        </form>

        <form onSubmit={createBrief} className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
          <h2 className="text-lg font-semibold">2) Campaign Brief</h2>
          <div className="mt-3 space-y-2">
            {Object.entries(briefForm).map(([key, val]) => (
              <input
                key={key}
                className="w-full rounded border px-3 py-2 text-sm"
                placeholder={key}
                value={val}
                onChange={(e) => setBriefForm((v) => ({ ...v, [key]: e.target.value }))}
              />
            ))}
          </div>
          <button
            disabled={!canUseWorkspaceRoutes || busy}
            className="mt-3 rounded bg-mint px-3 py-2 text-sm font-medium text-white disabled:opacity-50"
          >
            Create brief
          </button>
          {brief && <p className="mt-2 text-xs text-slate-600">Brief ID: {brief.id}</p>}
        </form>

        <form onSubmit={createPlan} className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
          <h2 className="text-lg font-semibold">3) Content Plan</h2>
          <input
            className="mt-3 w-full rounded border px-3 py-2 text-sm"
            type="date"
            value={planForm.week_start}
            onChange={(e) => setPlanForm((v) => ({ ...v, week_start: e.target.value }))}
          />
          <select
            className="mt-2 w-full rounded border px-3 py-2 text-sm"
            value={planForm.execution_mode}
            onChange={(e) =>
              setPlanForm((v) => ({
                ...v,
                execution_mode: e.target.value as 'human_production_guide' | 'ai_generated_asset',
              }))
            }
          >
            <option value="human_production_guide">human_production_guide</option>
            <option value="ai_generated_asset">ai_generated_asset</option>
          </select>
          <p className="mt-3 text-xs font-medium text-slate-600">Targets</p>
          <div className="mt-1 flex flex-wrap gap-2 text-xs">
            {(['ig_reel', 'ig_post', 'fb_post'] as const).map((target) => (
              <label key={target} className="flex items-center gap-1 rounded border px-2 py-1">
                <input
                  type="checkbox"
                  checked={planForm.targets.includes(target)}
                  onChange={(e) => {
                    setPlanForm((v) => {
                      const next = e.target.checked
                        ? [...v.targets, target]
                        : v.targets.filter((x) => x !== target)
                      return { ...v, targets: next }
                    })
                  }}
                />
                {target}
              </label>
            ))}
          </div>
          <button
            disabled={!brief || planForm.targets.length === 0 || busy}
            className="mt-3 rounded bg-ink px-3 py-2 text-sm font-medium text-white disabled:opacity-50"
          >
            Generate plan
          </button>
        </form>
      </section>

      <section className="mt-6 grid gap-4 lg:grid-cols-3">
        <div className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm lg:col-span-2">
          <h2 className="text-lg font-semibold">4) Review and Transitions</h2>
          <p className="mt-1 text-xs text-slate-600">
            Allowed flow: draft/rejected -&gt; in_review -&gt; approved/rejected.
          </p>
          <div className="mt-4 grid gap-3">
            {plan?.content_items?.map((item) => (
              <article key={item.id} className="rounded-xl border border-slate-200 p-3">
                <div className="flex flex-wrap items-center gap-2">
                  <strong className="text-sm">{item.target_platform}</strong>
                  <span className={`rounded px-2 py-0.5 text-xs font-medium ${statusColor(item.status)}`}>
                    {item.status}
                  </span>
                  <button
                    className="ml-auto rounded border px-2 py-1 text-xs"
                    onClick={() => setSelectedItemId(item.id)}
                  >
                    Select
                  </button>
                </div>
                <p className="mt-2 text-sm text-slate-700">{item.primary_angle}</p>
                <p className="mt-1 text-xs text-slate-500">{item.caption_draft ?? 'No caption'}</p>
                <div className="mt-3 flex flex-wrap gap-2">
                  <button
                    className="rounded bg-amber-600 px-2 py-1 text-xs text-white"
                    onClick={() => transitionItem(item.id, 'submit-review')}
                  >
                    Submit review
                  </button>
                  <button
                    className="rounded bg-emerald-700 px-2 py-1 text-xs text-white"
                    onClick={() => transitionItem(item.id, 'approve')}
                  >
                    Approve
                  </button>
                  <button
                    className="rounded bg-rose-700 px-2 py-1 text-xs text-white"
                    onClick={() => transitionItem(item.id, 'reject')}
                  >
                    Reject
                  </button>
                </div>
              </article>
            ))}
            {!plan && <p className="text-sm text-slate-500">Generate a content plan to review items.</p>}
          </div>
        </div>

        <aside className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
          <h2 className="text-lg font-semibold">5) Agent Trace Panel</h2>
          <p className="mt-1 text-xs text-slate-600">Inspect what each agent produced for the selected item.</p>
          <p className="mt-3 text-xs text-slate-500">Selected item: {selectedItem?.id ?? 'none'}</p>
          <button
            disabled={!selectedItemId || busy}
            onClick={loadAgentRuns}
            className="mt-3 rounded bg-ink px-3 py-2 text-xs font-medium text-white disabled:opacity-50"
          >
            Load agent runs
          </button>
          <div className="mt-4 space-y-2">
            {agentRuns.map((run) => (
              <div key={run.id} className="rounded border border-slate-200 p-2">
                <p className="text-xs font-semibold">{run.agent_name}</p>
                <p className="text-xs text-slate-600">{run.reasoning_summary ?? 'No summary'}</p>
                <pre className="mt-1 max-h-24 overflow-auto rounded bg-slate-100 p-2 text-[10px]">
                  {JSON.stringify(run.output_snapshot, null, 2)}
                </pre>
              </div>
            ))}
          </div>
        </aside>
      </section>
    </main>
  )
}
