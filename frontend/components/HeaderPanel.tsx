import type { Dispatch, SetStateAction } from "react";

type HeaderProps = {
  apiBase: string;
  setApiBase: Dispatch<SetStateAction<string>>;
  error: string;
  notice: string;
  busy: boolean;
  onLoadExisting: () => void;
};

export function HeaderPanel({ apiBase, setApiBase, error, notice, busy, onLoadExisting }: HeaderProps) {
  return (
    <header className="mb-6 rounded-2xl border border-black/10 bg-white/80 p-5 shadow-sm backdrop-blur">
      <h1 className="text-2xl font-semibold sm:text-3xl">ContentForge Console</h1>
      <p className="mt-2 text-sm text-slate-600">
        Workspace -&gt; Brief -&gt; Plan -&gt; Review transitions -&gt; Edit/Export/Feedback -&gt; Agent trace
      </p>
      <div className="mt-4 flex flex-col gap-2 sm:flex-row sm:items-center">
        <label className="text-sm font-medium">API Base URL</label>
        <input
          value={apiBase}
          onChange={(e) => setApiBase(e.target.value)}
          className="w-full rounded-md border border-slate-300 bg-white px-3 py-2 text-sm sm:max-w-xl"
        />
        <button
          type="button"
          disabled={busy}
          onClick={onLoadExisting}
          className="rounded bg-slate-800 px-3 py-2 text-sm font-medium text-white disabled:opacity-60"
        >
          Load existing data
        </button>
      </div>
      {error && <p className="mt-3 rounded bg-rose-100 px-3 py-2 text-sm text-rose-800">{error}</p>}
      {notice && <p className="mt-3 rounded bg-emerald-100 px-3 py-2 text-sm text-emerald-800">{notice}</p>}
    </header>
  );
}
