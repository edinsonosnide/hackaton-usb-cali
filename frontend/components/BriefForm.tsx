import type { FormEvent } from "react";
import type { Dispatch, SetStateAction } from "react";
import type { CampaignBrief } from "../lib/types";

type BriefFormProps = {
  busy: boolean;
  canUseWorkspaceRoutes: boolean;
  brief: CampaignBrief | null;
  briefForm: { title: string; goal: string; audience: string; offer: string; tone: string; cta: string };
  setBriefForm: Dispatch<SetStateAction<{ title: string; goal: string; audience: string; offer: string; tone: string; cta: string }>>;
  onSubmit: (e: FormEvent) => void;
};

export function BriefForm({ busy, canUseWorkspaceRoutes, brief, briefForm, setBriefForm, onSubmit }: BriefFormProps) {
  return (
    <form onSubmit={onSubmit} className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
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
        className="mt-3 rounded bg-teal-700 px-3 py-2 text-sm font-medium text-white disabled:opacity-50"
      >
        Create brief
      </button>
      {brief && <p className="mt-2 text-xs text-slate-600">Brief ID: {brief.id}</p>}
    </form>
  );
}
