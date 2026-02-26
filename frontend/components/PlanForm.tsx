import type { FormEvent } from "react";
import type { Dispatch, SetStateAction } from "react";
import type { ExecutionMode, PlatformTarget } from "../lib/types";

type PlanFormProps = {
  busy: boolean;
  hasBrief: boolean;
  planForm: {
    week_start: string;
    targets: PlatformTarget[];
    execution_mode: ExecutionMode;
  };
  setPlanForm: Dispatch<SetStateAction<{ week_start: string; targets: PlatformTarget[]; execution_mode: ExecutionMode }>>;
  onSubmit: (e: FormEvent) => void;
};

const targets: PlatformTarget[] = ["ig_reel", "ig_post", "fb_post"];

export function PlanForm({ busy, hasBrief, planForm, setPlanForm, onSubmit }: PlanFormProps) {
  return (
    <form onSubmit={onSubmit} className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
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
        onChange={(e) => setPlanForm((v) => ({ ...v, execution_mode: e.target.value as ExecutionMode }))}
      >
        <option value="human_production_guide">human_production_guide</option>
        <option value="ai_generated_asset">ai_generated_asset</option>
      </select>
      <p className="mt-3 text-xs font-medium text-slate-600">Targets</p>
      <div className="mt-1 flex flex-wrap gap-2 text-xs">
        {targets.map((target) => (
          <label key={target} className="flex items-center gap-1 rounded border px-2 py-1">
            <input
              type="checkbox"
              checked={planForm.targets.includes(target)}
              onChange={(e) => {
                setPlanForm((v) => {
                  const next = e.target.checked ? [...v.targets, target] : v.targets.filter((x) => x !== target);
                  return { ...v, targets: next };
                });
              }}
            />
            {target}
          </label>
        ))}
      </div>
      <button
        disabled={!hasBrief || planForm.targets.length === 0 || busy}
        className="mt-3 rounded bg-slate-900 px-3 py-2 text-sm font-medium text-white disabled:opacity-50"
      >
        Generate plan
      </button>
    </form>
  );
}
