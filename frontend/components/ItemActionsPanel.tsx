import { useState } from "react";

import type { ContentItem, ExecutionMode, FeedbackRating, PlatformTarget } from "../lib/types";

type ItemActionsPanelProps = {
  busy: boolean;
  selectedItem: ContentItem | undefined;
  onPatch: (payload: { caption_draft: string; hashtags: string[] }) => Promise<void>;
  onCreateExport: (payload: { package_type: PlatformTarget; execution_mode: ExecutionMode }) => Promise<void>;
  onSubmitFeedback: (payload: { human_rating: FeedbackRating; rating_reason: string; platform_metrics: { reach: number } }) => Promise<void>;
};

export function ItemActionsPanel({ busy, selectedItem, onPatch, onCreateExport, onSubmitFeedback }: ItemActionsPanelProps) {
  const [captionDraft, setCaptionDraft] = useState("");
  const [hashtagsRaw, setHashtagsRaw] = useState("#contentforge,#marketing");
  const [packageType, setPackageType] = useState<PlatformTarget>("ig_reel");
  const [feedbackRating, setFeedbackRating] = useState<FeedbackRating>("ok");
  const [feedbackReason, setFeedbackReason] = useState("Solid draft");
  const [reach, setReach] = useState<number>(100);

  return (
    <section className="mt-4 grid gap-4 lg:grid-cols-3">
      <div className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
        <h3 className="text-base font-semibold">6) Edit Content Item</h3>
        <p className="mt-1 text-xs text-slate-500">Selected: {selectedItem?.id ?? "none"}</p>
        <textarea
          className="mt-3 h-24 w-full rounded border px-3 py-2 text-sm"
          placeholder="caption_draft"
          value={captionDraft}
          onChange={(e) => setCaptionDraft(e.target.value)}
        />
        <input
          className="mt-2 w-full rounded border px-3 py-2 text-sm"
          placeholder="hashtags comma separated"
          value={hashtagsRaw}
          onChange={(e) => setHashtagsRaw(e.target.value)}
        />
        <button
          disabled={!selectedItem || busy}
          onClick={() =>
            onPatch({
              caption_draft: captionDraft,
              hashtags: hashtagsRaw
                .split(",")
                .map((h) => h.trim())
                .filter(Boolean),
            })
          }
          className="mt-3 rounded bg-slate-900 px-3 py-2 text-xs font-medium text-white disabled:opacity-50"
        >
          Save patch
        </button>
      </div>

      <div className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
        <h3 className="text-base font-semibold">7) Create Export</h3>
        <p className="mt-1 text-xs text-slate-500">Mode must match selected item mode.</p>
        <select className="mt-3 w-full rounded border px-3 py-2 text-sm" value={packageType} onChange={(e) => setPackageType(e.target.value as PlatformTarget)}>
          <option value="ig_reel">ig_reel</option>
          <option value="ig_post">ig_post</option>
          <option value="fb_post">fb_post</option>
        </select>
        <button
          disabled={!selectedItem || busy}
          onClick={() => onCreateExport({ package_type: packageType, execution_mode: selectedItem?.execution_mode ?? "human_production_guide" })}
          className="mt-3 rounded bg-teal-700 px-3 py-2 text-xs font-medium text-white disabled:opacity-50"
        >
          Create export
        </button>
      </div>

      <div className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
        <h3 className="text-base font-semibold">8) Submit Feedback</h3>
        <select
          className="mt-3 w-full rounded border px-3 py-2 text-sm"
          value={feedbackRating}
          onChange={(e) => setFeedbackRating(e.target.value as FeedbackRating)}
        >
          <option value="good">good</option>
          <option value="ok">ok</option>
          <option value="bad">bad</option>
        </select>
        <input
          className="mt-2 w-full rounded border px-3 py-2 text-sm"
          value={feedbackReason}
          onChange={(e) => setFeedbackReason(e.target.value)}
          placeholder="reason"
        />
        <input
          className="mt-2 w-full rounded border px-3 py-2 text-sm"
          type="number"
          value={reach}
          onChange={(e) => setReach(Number(e.target.value))}
          placeholder="reach"
        />
        <button
          disabled={!selectedItem || busy}
          onClick={() => onSubmitFeedback({ human_rating: feedbackRating, rating_reason: feedbackReason, platform_metrics: { reach } })}
          className="mt-3 rounded bg-amber-700 px-3 py-2 text-xs font-medium text-white disabled:opacity-50"
        >
          Submit feedback
        </button>
      </div>
    </section>
  );
}
