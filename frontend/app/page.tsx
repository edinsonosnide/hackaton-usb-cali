"use client";

import { useEffect, useMemo, useState } from "react";
import type { FormEvent } from "react";

import { AgentTracePanel } from "../components/AgentTracePanel";
import { BriefForm } from "../components/BriefForm";
import { HeaderPanel } from "../components/HeaderPanel";
import { ItemActionsPanel } from "../components/ItemActionsPanel";
import { PlanForm } from "../components/PlanForm";
import { ReviewPanel } from "../components/ReviewPanel";
import { WorkspaceForm } from "../components/WorkspaceForm";
import { apiFetch } from "../lib/api";
import type {
  AgentRun,
  CampaignBrief,
  ContentPlan,
  ExecutionMode,
  FeedbackRating,
  PlatformTarget,
  Workspace,
} from "../lib/types";

const API_DEFAULT = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";
const STORAGE_WORKSPACE = "contentforge.workspace";
const STORAGE_API_BASE = "contentforge.api_base";

export default function Page() {
  const [apiBase, setApiBase] = useState(API_DEFAULT);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

  const [workspace, setWorkspace] = useState<Workspace | null>(null);
  const [brief, setBrief] = useState<CampaignBrief | null>(null);
  const [plan, setPlan] = useState<ContentPlan | null>(null);
  const [selectedItemId, setSelectedItemId] = useState("");
  const [agentRuns, setAgentRuns] = useState<AgentRun[]>([]);

  const [wsForm, setWsForm] = useState({ name: "ContentForge Demo", industry: "tech", timezone: "UTC" });
  const [briefForm, setBriefForm] = useState({
    title: "Spring launch",
    goal: "Generate awareness for launch",
    audience: "Small business owners",
    offer: "New automation workflow",
    tone: "direct",
    cta: "Start free",
  });
  const [planForm, setPlanForm] = useState({
    week_start: "2026-03-02",
    targets: ["ig_reel", "ig_post", "fb_post"] as PlatformTarget[],
    execution_mode: "human_production_guide" as ExecutionMode,
  });

  const canUseWorkspaceRoutes = !!workspace?.id;

  const selectedItem = useMemo(
    () => plan?.content_items.find((item) => item.id === selectedItemId),
    [plan?.content_items, selectedItemId],
  );

  useEffect(() => {
    const storedWorkspace = window.localStorage.getItem(STORAGE_WORKSPACE);
    const storedApiBase = window.localStorage.getItem(STORAGE_API_BASE);

    if (storedWorkspace) {
      try {
        setWorkspace(JSON.parse(storedWorkspace) as Workspace);
      } catch {
        window.localStorage.removeItem(STORAGE_WORKSPACE);
      }
    }

    if (storedApiBase) {
      setApiBase(storedApiBase);
    }
  }, []);

  useEffect(() => {
    if (workspace) {
      window.localStorage.setItem(STORAGE_WORKSPACE, JSON.stringify(workspace));
    }
  }, [workspace]);

  useEffect(() => {
    window.localStorage.setItem(STORAGE_API_BASE, apiBase);
  }, [apiBase]);

  function clearMessages() {
    setError("");
    setNotice("");
  }

  async function createWorkspace(e: FormEvent) {
    e.preventDefault();
    clearMessages();
    setBusy(true);
    try {
      const created = await apiFetch<Workspace>("/workspaces", { method: "POST", body: JSON.stringify(wsForm) }, apiBase);
      setWorkspace(created);
      setNotice(`Workspace created: ${created.id}`);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function loadExistingData() {
    clearMessages();
    setBusy(true);
    try {
      const workspaces = await apiFetch<Workspace[]>("/workspaces", { method: "GET" }, apiBase);
      if (workspaces.length === 0) {
        throw new Error("No workspaces found in database");
      }

      let selectedWorkspace = workspaces[0];
      let briefs: CampaignBrief[] = [];
      let plans: Array<{ id: string }> = [];

      for (const candidate of workspaces) {
        const candidateBriefs = await apiFetch<CampaignBrief[]>(
          `/workspaces/${candidate.id}/campaign-briefs`,
          { method: "GET" },
          apiBase,
          candidate.id,
        );
        const candidatePlans = await apiFetch<Array<{ id: string }>>(
          `/workspaces/${candidate.id}/content-plans`,
          { method: "GET" },
          apiBase,
          candidate.id,
        );
        if (candidateBriefs.length > 0 || candidatePlans.length > 0) {
          selectedWorkspace = candidate;
          briefs = candidateBriefs;
          plans = candidatePlans;
          break;
        }
      }

      if (briefs.length === 0 && plans.length === 0) {
        briefs = await apiFetch<CampaignBrief[]>(
          `/workspaces/${selectedWorkspace.id}/campaign-briefs`,
          { method: "GET" },
          apiBase,
          selectedWorkspace.id,
        );
        plans = await apiFetch<Array<{ id: string }>>(
          `/workspaces/${selectedWorkspace.id}/content-plans`,
          { method: "GET" },
          apiBase,
          selectedWorkspace.id,
        );
      }

      setWorkspace(selectedWorkspace);
      setBrief(briefs[0] ?? null);

      if (plans.length > 0) {
        const planData = await apiFetch<ContentPlan>(
          `/workspaces/${selectedWorkspace.id}/content-plans/${plans[0].id}`,
          { method: "GET" },
          apiBase,
          selectedWorkspace.id,
        );
        setPlan(planData);
        setSelectedItemId(planData.content_items[0]?.id ?? "");
      } else {
        setPlan(null);
        setSelectedItemId("");
      }

      setNotice(
        `Loaded workspace ${selectedWorkspace.id} with ${briefs.length} brief(s) and ${plans.length} content plan(s)`,
      );
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function createBrief(e: FormEvent) {
    e.preventDefault();
    if (!workspace) return;
    clearMessages();
    setBusy(true);
    try {
      const created = await apiFetch<CampaignBrief>(
        `/workspaces/${workspace.id}/campaign-briefs`,
        { method: "POST", body: JSON.stringify({ ...briefForm, constraints: {} }) },
        apiBase,
        workspace.id,
      );
      setBrief(created);
      setNotice(`Campaign brief created: ${created.id}`);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function createPlan(e: FormEvent) {
    e.preventDefault();
    if (!workspace || !brief) return;
    clearMessages();
    setBusy(true);
    try {
      const workflow = await apiFetch<{ content_plan_id: string }>(
        `/workspaces/${workspace.id}/content-plans`,
        {
          method: "POST",
          body: JSON.stringify({
            campaign_brief_id: brief.id,
            week_start: planForm.week_start,
            targets: planForm.targets,
            execution_mode: planForm.execution_mode,
          }),
        },
        apiBase,
        workspace.id,
      );

      const planData = await apiFetch<ContentPlan>(
        `/workspaces/${workspace.id}/content-plans/${workflow.content_plan_id}`,
        { method: "GET" },
        apiBase,
        workspace.id,
      );
      setPlan(planData);
      setSelectedItemId(planData.content_items[0]?.id ?? "");
      setNotice(`Plan loaded with ${planData.content_items.length} items`);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function refreshPlan() {
    if (!workspace || !plan) return;
    const updated = await apiFetch<ContentPlan>(
      `/workspaces/${workspace.id}/content-plans/${plan.id}`,
      { method: "GET" },
      apiBase,
      workspace.id,
    );
    setPlan(updated);
  }

  async function transitionItem(itemId: string, action: "submit-review" | "approve" | "reject") {
    if (!workspace) return;
    clearMessages();
    setBusy(true);
    try {
      let body: string | undefined;
      if (action === "reject") {
        const reason = window.prompt("Reject reason") ?? "";
        if (!reason.trim()) {
          setBusy(false);
          return;
        }
        body = JSON.stringify({ reason });
      }

      await apiFetch(
        `/workspaces/${workspace.id}/content-items/${itemId}/${action}`,
        { method: "POST", body },
        apiBase,
        workspace.id,
      );
      await refreshPlan();
      setNotice(`Transition executed: ${action}`);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function loadAgentRuns() {
    if (!workspace || !selectedItemId) return;
    clearMessages();
    setBusy(true);
    try {
      const runs = await apiFetch<AgentRun[]>(
        `/workspaces/${workspace.id}/content-items/${selectedItemId}/agent-runs`,
        { method: "GET" },
        apiBase,
        workspace.id,
      );
      setAgentRuns(runs);
      setNotice(`Loaded ${runs.length} agent runs`);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function patchSelectedItem(payload: { caption_draft: string; hashtags: string[] }) {
    if (!workspace || !selectedItem) return;
    clearMessages();
    setBusy(true);
    try {
      await apiFetch(
        `/workspaces/${workspace.id}/content-items/${selectedItem.id}`,
        { method: "PATCH", body: JSON.stringify(payload) },
        apiBase,
        workspace.id,
      );
      await refreshPlan();
      setNotice("Content item updated");
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function createExport(payload: { package_type: PlatformTarget; execution_mode: ExecutionMode }) {
    if (!workspace || !selectedItem) return;
    clearMessages();
    setBusy(true);
    try {
      const response = await apiFetch<{ export_id: string; version: number }>(
        `/workspaces/${workspace.id}/content-items/${selectedItem.id}/exports`,
        { method: "POST", body: JSON.stringify(payload) },
        apiBase,
        workspace.id,
      );
      setNotice(`Export created: ${response.export_id} (v${response.version})`);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function submitFeedback(payload: {
    human_rating: FeedbackRating;
    rating_reason: string;
    platform_metrics: { reach: number };
  }) {
    if (!workspace || !selectedItem) return;
    clearMessages();
    setBusy(true);
    try {
      await apiFetch(
        `/workspaces/${workspace.id}/content-items/${selectedItem.id}/feedback`,
        { method: "POST", body: JSON.stringify(payload) },
        apiBase,
        workspace.id,
      );
      setNotice("Feedback submitted");
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="mx-auto max-w-7xl px-4 py-6 sm:px-6">
      <HeaderPanel
        apiBase={apiBase}
        setApiBase={setApiBase}
        error={error}
        notice={notice}
        busy={busy}
        onLoadExisting={loadExistingData}
      />

      <section className="grid gap-4 lg:grid-cols-3">
        <WorkspaceForm busy={busy} workspace={workspace} wsForm={wsForm} setWsForm={setWsForm} onSubmit={createWorkspace} />
        <BriefForm
          busy={busy}
          canUseWorkspaceRoutes={canUseWorkspaceRoutes}
          brief={brief}
          briefForm={briefForm}
          setBriefForm={setBriefForm}
          onSubmit={createBrief}
        />
        <PlanForm busy={busy} hasBrief={!!brief} planForm={planForm} setPlanForm={setPlanForm} onSubmit={createPlan} />
      </section>

      <section className="mt-6 grid gap-4 lg:grid-cols-3">
        <ReviewPanel plan={plan} onSelect={setSelectedItemId} onTransition={transitionItem} />
        <AgentTracePanel busy={busy} selectedItemId={selectedItemId} agentRuns={agentRuns} onLoad={loadAgentRuns} />
      </section>

      <ItemActionsPanel
        busy={busy}
        selectedItem={selectedItem}
        onPatch={patchSelectedItem}
        onCreateExport={createExport}
        onSubmitFeedback={submitFeedback}
      />
    </main>
  );
}
