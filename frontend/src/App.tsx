export default function App() {
  return (
    <main className="grid min-h-dvh place-items-center bg-slate-50 p-6 text-slate-950 dark:bg-slate-950 dark:text-slate-50">
      <section className="w-full max-w-xl rounded-2xl border border-slate-200 bg-white p-8 dark:border-slate-800 dark:bg-slate-900">
        <p className="text-sm font-medium text-indigo-700 dark:text-indigo-300">Portfolio demo</p>
        <h1 className="mt-2 text-3xl font-semibold">AI Assistant Demo</h1>
        <p className="mt-3 text-slate-600 dark:text-slate-300">
          A chat assistant for exploring the web, asking questions about documents, and drafting emails.
        </p>
        <p className="mt-4 text-sm text-slate-500 dark:text-slate-400">
          These features are not available in this preview yet.
        </p>
      </section>
    </main>
  )
}
