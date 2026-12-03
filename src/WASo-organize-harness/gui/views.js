// 管理 GUI が読み込むビュー。名前は organize/plugin.py の GUI_VIEWS に合わせる。
export { createStructure } from './structure.js';
export { createProcess } from './process.js';

document.head.append(Object.assign(document.createElement('link'), {
  rel: 'stylesheet', href: new URL('./views.css', import.meta.url).href,
}));
