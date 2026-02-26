import type { FormEvent } from "react";
import type { Dispatch, SetStateAction } from "react";
import type { Workspace } from "../lib/types";

type WorkspaceFormProps = {
  busy: boolean;
  workspace: Workspace | null;
  wsForm: { name: string; industry: string; timezone: string };
  setWsForm: Dispatch<SetStateAction<{ name: string; industry: string; timezone: string }>>;
  onSubmit: (e: FormEvent) => void;
};

export function WorkspaceForm({ busy, workspace, wsForm, setWsForm, onSubmit }: WorkspaceFormProps) {
  return (
    <form onSubmit={onSubmit} className="rounded-2xl border border-black/10 bg-white p-4 shadow-sm">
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
      <button disabled={busy} className="mt-3 rounded bg-orange-700 px-3 py-2 text-sm font-medium text-white">
        Create workspace
      </button>
      {workspace && <p className="mt-2 text-xs text-slate-600">Workspace ID: {workspace.id}</p>}
    </form>
  );
}
