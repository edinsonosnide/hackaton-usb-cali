import type { ContentItem, ContentPlan, ContentStatus } from "../lib/types";

function statusColor(status: ContentStatus) {
  switch (status) {
    case "draft":
      return "bg-slate-200 text-slate-700";
    case "in_review":
      return "bg-amber-200 text-amber-800";
    case "approved":
      return "bg-emerald-200 text-emerald-800";
    case "ready_to_post":
      return "bg-teal-200 text-teal-800";
    case "rejected":
      return "bg-rose-200 text-rose-800";
    default:
      return "bg-slate-200 text-slate-700";
  }
}

type ReviewPanelProps = {
  plan: ContentPlan | null;
  onSelect: (itemId: string) => void;
  onTransition: (itemId: string, action: "submit-review" | "approve" | "reject") => void;
};

export function ReviewPanel({ plan, onSelect, onTransition }: ReviewPanelProps) {
  return (
    <div className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm lg:col-span-2">
      <h2 className="text-lg font-semibold">4) Review and Transitions</h2>
      <p className="mt-1 text-xs text-slate-600">Allowed flow: draft/rejected -&gt; in_review -&gt; approved/rejected.</p>
      <div className="mt-4 grid gap-3">
        {plan?.content_items?.map((item: ContentItem) => (
          <article key={item.id} className="rounded-xl border border-slate-200 p-3">
            <div className="flex flex-wrap items-center gap-2">
              <strong className="text-sm">{item.target_platform}</strong>
              <span className={`rounded px-2 py-0.5 text-xs font-medium ${statusColor(item.status)}`}>{item.status}</span>
              <button className="ml-auto rounded border px-2 py-1 text-xs" onClick={() => onSelect(item.id)}>
                Select
              </button>
            </div>
            <p className="mt-2 text-sm text-slate-700">{item.primary_angle}</p>
            <p className="mt-1 text-xs text-slate-500">{item.caption_draft ?? "No caption"}</p>
            <div className="mt-3 flex flex-wrap gap-2">
              <button className="rounded bg-amber-600 px-2 py-1 text-xs text-white" onClick={() => onTransition(item.id, "submit-review")}>Submit review</button>
              <button className="rounded bg-emerald-700 px-2 py-1 text-xs text-white" onClick={() => onTransition(item.id, "approve")}>Approve</button>
              <button className="rounded bg-rose-700 px-2 py-1 text-xs text-white" onClick={() => onTransition(item.id, "reject")}>Reject</button>
            </div>
          </article>
        ))}
        {!plan && <p className="text-sm text-slate-500">Generate a content plan to review items.</p>}
      </div>
    </div>
  );
}
