// 管理システムのサーバーの API。パスは同じオリジンからの相対で書く。
// 403 の応答は、forbidden の印を持つ Error にする（docs/society/design-gui.md「ペアリング」）。
// 400 などの応答は、サーバーが返した理由を持つ Error にする。

// ページの URL の ?session= を、全ての要求に添える。同じ Σ にほかのプロジェクトのセッションがあっても、表示するセッションを固定する。
export function withSession(path) {
  const session = new URLSearchParams(globalThis.location?.search ?? '').get('session');
  if (!session) return path;
  return `${path}${path.includes('?') ? '&' : '?'}session=${encodeURIComponent(session)}`;
}

export async function request(method, path, body) {
  const init = { method, headers: {}, credentials: 'same-origin' };
  if (body !== undefined) {
    init.headers['Content-Type'] = 'application/json';
    init.body = JSON.stringify(body);
  }
  const res = await fetch(withSession(path), init);
  const text = await res.text();
  if (!res.ok) {
    // 理由が JSON でないときは、本文の先頭を使う
    let reason = text.slice(0, 300);
    try { reason = JSON.parse(text).error ?? reason; } catch { reason = text.slice(0, 300); }
    const err = new Error(reason);
    err.status = res.status;
    err.forbidden = res.status === 403;
    // 上の帯が 403 の理由を、次の POST の成功まで出し続ける（design-gui.md「403 と接続の表示」）
    if (err.forbidden) globalThis.dispatchEvent?.(new CustomEvent('waso-forbidden', { detail: reason }));
    throw err;
  }
  if (method === 'POST') globalThis.dispatchEvent?.(new CustomEvent('waso-post-ok'));
  return text ? JSON.parse(text) : null;
}

const encodeId = (v) => encodeURIComponent(String(v));

export const api = {
  state: () => request('GET', '/api/state'),
  harnesses: () => request('GET', '/api/harnesses'),
  // ほかのハーネスの API。path は /api/<ハーネス>/… である。
  get: (path, query = {}) => request('GET', `${path}?${new URLSearchParams(query)}`),
  post: (path, body) => request('POST', path, body),
  pair: (token) => request('POST', '/api/pair', { token }),
  contextText: (contextId) => request('GET', `/api/context/${encodeId(contextId)}/text`),
  // 各部分の位置と長さ。preview は保存しないで、編集中の内容から求める。
  contextParts: (contextId) => request('GET', `/api/context/${encodeId(contextId)}/parts`),
  previewContext: (contextId, { files, points, instruction }) =>
    request('POST', `/api/context/${encodeId(contextId)}/preview`, { files, points, instruction }),
  saveContext: (contextId, { files, points, instruction }) =>
    request('POST', `/api/context/${encodeId(contextId)}`, { files, points, instruction }),
  versions: (contextId) => request('GET', `/api/context/${encodeId(contextId)}/versions`),
  revert: (contextId, version) => request('POST', `/api/context/${encodeId(contextId)}/revert`, { version }),
  stop: (agentId, body) => request('POST', `/api/agent/${encodeId(agentId)}/stop`, body),
  ask: (agentId, text) => request('POST', `/api/agent/${encodeId(agentId)}/ask`, { text }),
  history: (filters) => request('GET', `/api/history?${new URLSearchParams(filters)}`),
  stats: () => request('GET', '/api/stats'),
  sendInstruction: (text) => request('POST', '/api/instruction', { text }),
  decide: (msgId, decision, note) => request('POST', '/api/decide', { msg_id: msgId, decision, note }),
  decideReview: (reviewId, decision, note) => request('POST', `/api/review/${encodeId(reviewId)}`, { decision, note }),
  addTask: (title) => request('POST', '/api/task', { title }),
  setTask: (taskId, state) => request('POST', `/api/task/${encodeId(taskId)}`, { state }),
  grant: (grant) => request('POST', '/api/grant', { grant }),
  startTrial: (version) => request('POST', '/api/trial', { version }),
  trialTask: (trialId, task, action) => request('POST', `/api/trial/${encodeId(trialId)}/task`, { task, action }),
  trialTiming: (trialId, rows) => request('POST', `/api/trial/${encodeId(trialId)}/timing`, { rows }),
  trialAnswer: (trialId, kind, values) => request('POST', `/api/trial/${encodeId(trialId)}/answer`, { kind, values }),
  trialResult: (trialId) => request('GET', `/api/trial/${encodeId(trialId)}`),
};
