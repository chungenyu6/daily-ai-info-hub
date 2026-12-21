"""Shared client-side Private GitHub Gist sync JavaScript snippet for daily-ai-info-hub."""

GIST_SYNC_JS = r"""
    window.HubGistSync = (() => {
      const SYNC_CFG_KEY = "daily_ai_info_hub_gist_sync_v1";
      const READ_KEY = "daily_ai_info_hub_read_dates_v1";
      const TS_KEY = "daily_ai_info_hub_sync_ts_v1";
      const GIST_FILENAME = "daily_ai_info_hub_state.json";
      let pushTimer = null;
      let syncInFlight = false;
      let pendingSync = false;
      const pendingKeys = new Set();
      const listeners = new Set();

      function readJson(k, fallback) {
        try {
          const raw = localStorage.getItem(k);
          return raw ? JSON.parse(raw) : fallback;
        } catch (e) {
          return fallback;
        }
      }
      function writeJson(k, val) {
        try { localStorage.setItem(k, JSON.stringify(val)); } catch (e) {}
      }

      function extractGistId(raw) {
        const s = String(raw || "").trim();
        if (!s) return "";
        const m = s.match(/([0-9a-f]{20,})/i);
        return m ? m[1] : s.split("/").pop().split("?")[0].split("#")[0].trim();
      }

      function getConfig() {
        return readJson(SYNC_CFG_KEY, {
          gistId: "", token: "", lastSyncAt: "", lastError: "",
          lastReadCount: null, lastBookmarkCount: null,
        });
      }
      function saveConfig(patch) {
        const next = { ...getConfig(), ...patch };
        writeJson(SYNC_CFG_KEY, next);
        notify();
        return next;
      }
      function clearConfig() {
        try { localStorage.removeItem(SYNC_CFG_KEY); } catch (e) {}
        notify();
      }
      function isConfigured() {
        const c = getConfig();
        return Boolean(c.gistId && c.token);
      }

      function getTsState() {
        const ts = readJson(TS_KEY, { read_dates: {}, bookmarks: {} });
        if (!ts.read_dates) ts.read_dates = {};
        if (!ts.bookmarks) ts.bookmarks = {};
        return ts;
      }

      function recordReadChange(dateStr, isRead) {
        if (!dateStr) return;
        const map = readJson(READ_KEY, {});
        if (isRead) map[dateStr] = true;
        else delete map[dateStr];
        writeJson(READ_KEY, map);
        const ts = getTsState();
        ts.read_dates[dateStr] = Date.now();
        writeJson(TS_KEY, ts);
      }

      function recordBookmarkChange(storageKey, itemId, isSaved) {
        if (!storageKey || !itemId) return;
        const ts = getTsState();
        ts.bookmarks[`${storageKey}::${itemId}`] = Date.now();
        writeJson(TS_KEY, ts);
      }

      function collectLocalSnapshot(knownKeys) {
        const readMap = readJson(READ_KEY, {});
        const ts = getTsState();
        const readOut = {};
        for (const [d, val] of Object.entries(readMap)) {
          if (val) readOut[d] = { v: true, t: ts.read_dates[d] || 1 };
        }
        for (const [d, t] of Object.entries(ts.read_dates)) {
          if (!(d in readOut) && t) readOut[d] = { v: false, t };
        }

        const keySet = new Set(knownKeys || []);
        try {
          for (let i = 0; i < localStorage.length; i++) {
            const k = localStorage.key(i);
            if (k && (k.includes("bookmarks_") || k.startsWith("ai_hub_bookmarks"))) keySet.add(k);
          }
        } catch (e) {}

        const bmOut = {};
        for (const bKey of keySet) {
          const bmMap = readJson(bKey, {});
          bmOut[bKey] = bmOut[bKey] || {};
          for (const [id, val] of Object.entries(bmMap)) {
            if (val) bmOut[bKey][id] = { v: true, t: ts.bookmarks[`${bKey}::${id}`] || 1 };
          }
        }
        for (const [comp, t] of Object.entries(ts.bookmarks)) {
          const sep = comp.indexOf("::");
          if (sep <= 0) continue;
          const bKey = comp.slice(0, sep);
          const id = comp.slice(sep + 2);
          bmOut[bKey] = bmOut[bKey] || {};
          if (!(id in bmOut[bKey]) && t) bmOut[bKey][id] = { v: false, t };
        }

        return { version: 1, updated_at: new Date().toISOString(), read_dates: readOut, bookmarks: bmOut };
      }

      function countSnapshot(snap) {
        let readCount = 0;
        let bookmarkCount = 0;
        for (const e of Object.values((snap && snap.read_dates) || {})) {
          if (normEntry(e).v) readCount++;
        }
        for (const entries of Object.values((snap && snap.bookmarks) || {})) {
          for (const e of Object.values(entries || {})) {
            if (normEntry(e).v) bookmarkCount++;
          }
        }
        return { readCount, bookmarkCount };
      }

      function normEntry(raw) {
        if (raw && typeof raw === "object" && "v" in raw) return { v: Boolean(raw.v), t: Number(raw.t || 1) };
        return { v: Boolean(raw), t: 1 };
      }

      function mergeSnapshots(localSnap, remoteSnap) {
        const merged = { version: 1, updated_at: new Date().toISOString(), read_dates: {}, bookmarks: {} };
        let localChanged = false;
        let remoteChanged = false;

        const rDates = (remoteSnap && remoteSnap.read_dates) || {};
        const lDates = localSnap.read_dates || {};
        for (const d of new Set([...Object.keys(lDates), ...Object.keys(rDates)])) {
          const le = d in lDates ? normEntry(lDates[d]) : { v: false, t: 0 };
          const re = d in rDates ? normEntry(rDates[d]) : { v: false, t: 0 };
          if (re.t > le.t) {
            merged.read_dates[d] = re;
            if (re.v !== le.v || le.t !== re.t) localChanged = true;
          } else {
            merged.read_dates[d] = le;
            if (le.v !== re.v || le.t !== re.t) remoteChanged = true;
          }
        }

        const rBms = (remoteSnap && remoteSnap.bookmarks) || {};
        const lBms = localSnap.bookmarks || {};
        for (const bKey of new Set([...Object.keys(lBms), ...Object.keys(rBms)])) {
          const lm = lBms[bKey] || {};
          const rm = rBms[bKey] || {};
          merged.bookmarks[bKey] = {};
          for (const id of new Set([...Object.keys(lm), ...Object.keys(rm)])) {
            const le = id in lm ? normEntry(lm[id]) : { v: false, t: 0 };
            const re = id in rm ? normEntry(rm[id]) : { v: false, t: 0 };
            if (re.t > le.t) {
              merged.bookmarks[bKey][id] = re;
              if (re.v !== le.v || le.t !== re.t) localChanged = true;
            } else {
              merged.bookmarks[bKey][id] = le;
              if (le.v !== re.v || le.t !== re.t) remoteChanged = true;
            }
          }
        }
        return { merged, localChanged, remoteChanged };
      }

      function applyMergedLocally(merged) {
        const readMap = {};
        const ts = { read_dates: {}, bookmarks: {} };
        for (const [d, e] of Object.entries(merged.read_dates || {})) {
          if (e.v) readMap[d] = true;
          if (e.t > 0) ts.read_dates[d] = e.t;
        }
        writeJson(READ_KEY, readMap);

        for (const [bKey, entries] of Object.entries(merged.bookmarks || {})) {
          const bmMap = {};
          for (const [id, e] of Object.entries(entries || {})) {
            if (e.v) bmMap[id] = true;
            if (e.t > 0) ts.bookmarks[`${bKey}::${id}`] = e.t;
          }
          writeJson(bKey, bmMap);
        }
        writeJson(TS_KEY, ts);
      }

      async function ghFetch(url, token, opts = {}) {
        const headers = {
          Accept: "application/vnd.github+json",
          Authorization: `Bearer ${token}`,
          "X-GitHub-Api-Version": "2022-11-28",
          ...(opts.body ? { "Content-Type": "application/json" } : {}),
          ...(opts.headers || {}),
        };
        const res = await fetch(url, { ...opts, headers });
        if (!res.ok) {
          const msg = await res.text().catch(() => "");
          let hint = "";
          if (res.status === 401) hint = "（Token 無效或已過期）";
          else if (res.status === 403) hint = "（請確認 Token 含 gist 或 Account→Gists 讀寫權限）";
          else if (res.status === 404) hint = "（找不到此 Gist ID，請確認手機與 Mac 填寫同一組 ID）";
          throw new Error(`GitHub API ${res.status}${hint}: ${msg.slice(0, 120)}`);
        }
        return res.json();
      }

      async function createPrivateGist(token, knownKeys) {
        const snap = collectLocalSnapshot(knownKeys);
        const counts = countSnapshot(snap);
        const data = await ghFetch("https://api.github.com/gists", token, {
          method: "POST",
          body: JSON.stringify({
            description: "daily-ai-info-hub cross-device read/unread & bookmarks sync state",
            public: false,
            files: { [GIST_FILENAME]: { content: JSON.stringify(snap, null, 2) } },
          }),
        });
        saveConfig({
          gistId: data.id,
          token,
          lastSyncAt: new Date().toISOString(),
          lastError: "",
          lastReadCount: counts.readCount,
          lastBookmarkCount: counts.bookmarkCount,
        });
        return data.id;
      }

      async function syncNow(knownKeys) {
        const cfg = getConfig();
        const gid = extractGistId(cfg.gistId);
        if (!gid || !cfg.token) return { ok: false, skipped: true };
        if (gid !== cfg.gistId) saveConfig({ gistId: gid });
        if (syncInFlight) {
          pendingSync = true;
          for (const k of (knownKeys || [])) pendingKeys.add(k);
          return { ok: false, queued: true };
        }
        syncInFlight = true;
        notify("syncing");
        try {
          const gist = await ghFetch(
            `https://api.github.com/gists/${encodeURIComponent(gid)}?t=${Date.now()}`,
            cfg.token,
            { cache: "no-store" }
          );
          const fileObj = gist.files && (gist.files[GIST_FILENAME] || Object.values(gist.files)[0]);
          let remoteSnap = null;
          if (fileObj) {
            let contentText = fileObj.content || "";
            if (fileObj.truncated && fileObj.raw_url) {
              const rawRes = await fetch(`${fileObj.raw_url}?t=${Date.now()}`, { cache: "no-store" });
              if (rawRes.ok) contentText = await rawRes.text();
            }
            if (contentText) {
              try { remoteSnap = JSON.parse(contentText); } catch (e) {}
            }
          }
          const localSnap = collectLocalSnapshot(knownKeys);
          const { merged, localChanged, remoteChanged } = mergeSnapshots(localSnap, remoteSnap);
          if (localChanged) applyMergedLocally(merged);
          if (remoteChanged || !fileObj) {
            const bodyStr = JSON.stringify({
              files: { [GIST_FILENAME]: { content: JSON.stringify(merged, null, 2) } },
            });
            await ghFetch(`https://api.github.com/gists/${encodeURIComponent(gid)}`, cfg.token, {
              method: "PATCH",
              body: bodyStr,
              keepalive: bodyStr.length < 60000,
            });
          }
          const counts = countSnapshot(merged);
          saveConfig({
            lastSyncAt: new Date().toISOString(),
            lastError: "",
            lastReadCount: counts.readCount,
            lastBookmarkCount: counts.bookmarkCount,
          });
          notify("ok", localChanged);
          return { ok: true, localChanged, remoteChanged, counts };
        } catch (err) {
          saveConfig({ lastError: String(err && err.message ? err.message : err) });
          notify("error");
          return { ok: false, error: err };
        } finally {
          syncInFlight = false;
          if (pendingSync) {
            pendingSync = false;
            const retryKeys = Array.from(pendingKeys);
            pendingKeys.clear();
            setTimeout(() => { syncNow(retryKeys); }, 50);
          }
        }
      }

      function schedulePush(knownKeys) {
        if (!isConfigured()) return;
        clearTimeout(pushTimer);
        pushTimer = setTimeout(() => { syncNow(knownKeys); }, 250);
      }

      function subscribe(fn) { listeners.add(fn); }
      function notify(status = "idle", localChanged = false) {
        for (const fn of listeners) {
          try { fn({ status, localChanged, config: getConfig() }); } catch (e) {}
        }
      }

      return {
        extractGistId,
        getConfig,
        saveConfig,
        clearConfig,
        isConfigured,
        recordReadChange,
        recordBookmarkChange,
        createPrivateGist,
        syncNow,
        schedulePush,
        subscribe,
      };
    })();
"""
