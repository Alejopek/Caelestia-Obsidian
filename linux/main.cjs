// Run the distribution bootstrap with the original profile, version and updater.
const electron = require('electron');
const { app, BrowserWindow } = electron;
const archive = '/usr/lib/obsidian/app.asar';
const metadata = require(archive + '/package.json');
app.setName(metadata.name);
app.getVersion = () => metadata.version;
app.setAppPath(archive);

// Only vault windows use Node in workers and webviews in Obsidian 1.15.
class GlassWindow extends BrowserWindow {
  constructor(options = {}) {
    const prefs = options.webPreferences;
    super(prefs?.nodeIntegrationInWorker && prefs.webviewTag
      ? { ...options, transparent: true, backgroundColor: '#00000000' }
      : options);
  }
}
const api = new Proxy(electron, {
  get(target, key) {
    return key === 'BrowserWindow' ? GlassWindow : target[key];
  }
});
const Module = require('node:module');
const load = Module._load;
Module._load = function (id, parent, ...args) {
  if (id === 'electron' && /\/obsidian(?:-[\d.]+)?\.asar\/main\.js$/.test(parent?.filename ?? '')) {
    return api;
  }
  return load.call(this, id, parent, ...args);
};
require(archive + '/main.js');
