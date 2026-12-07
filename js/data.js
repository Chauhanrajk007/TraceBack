const Data = (() => {
  let supabaseClient = null;
  let cachedSession = null;
  let lastSignup = null;
  const profileCache = {};

  const uid = () => (crypto.randomUUID ? crypto.randomUUID() : "id-" + Date.now() + "-" + Math.random().toString(16).slice(2));

  const DEMO_SESSION_KEY = "rtc_demo_session";

  const restoreDemoSession = () => {
    try {
      const raw = localStorage.getItem(DEMO_SESSION_KEY);
      cachedSession = raw ? JSON.parse(raw) : null;
    } catch {
      cachedSession = null;
    }
  };

  const isSupabaseReachable = async () => {
    if (!CONFIG.SUPABASE_URL || !CONFIG.SUPABASE_ANON_KEY) return false;
    try {
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), 2000);
      await fetch(`${CONFIG.SUPABASE_URL}/rest/v1/`, {
        method: "HEAD",
        mode: "no-cors",
        signal: controller.signal
      });
      clearTimeout(timer);
      return true;
    } catch {
      return false;
    }
  };

  const init = async () => {
    purgeSeedData();
    const reachable = await isSupabaseReachable();
    if (!reachable || !window.supabase || !window.supabase.createClient) {
      supabaseClient = null;
      restoreDemoSession();
      return;
    }
    try {
      supabaseClient = window.supabase.createClient(CONFIG.SUPABASE_URL, CONFIG.SUPABASE_ANON_KEY);
      supabaseClient.auth.onAuthStateChange((_event, session) => {
        cachedSession = session;
      });
      const { data } = await supabaseClient.auth.getSession();
      cachedSession = (data && data.session) || null;
    } catch {
      supabaseClient = null;
      restoreDemoSession();
    }
  };

  const DEMO_PROFILES = {
    "demo-user-aarav": "Aarav M.",
    "demo-user-sneha": "Sneha R.",
    "demo-user-karthik": "Karthik V.",
    "demo-user-meera": "Meera K.",
    "demo-user-rohan": "Rohan D.",
    "demo-user-ananya": "Ananya S.",
    "demo-user-vikram": "Vikram N.",
    "demo-user-divya": "Divya P.",
    "demo-user-zaid": "Zaid A."
  };

  const DEMO_PLACES = [
    {
      id: "demo-place-presidency",
      name: "Presidency University Library Steps",
      lat: 13.16824,
      lng: 77.53412,
      is_demo: true,
      created_at: "2022-08-14T09:30:00Z"
    },
    {
      id: "demo-place-cubbon",
      name: "Cubbon Park Old Banyan Bench",
      lat: 12.9763,
      lng: 77.5929,
      is_demo: true,
      created_at: "2021-11-05T07:15:00Z"
    },
    {
      id: "demo-place-nandi",
      name: "Nandi Hills Sunrise Wall",
      lat: 13.3702,
      lng: 77.6835,
      is_demo: true,
      created_at: "2023-01-22T06:05:00Z"
    }
  ];

  const DEMO_MEMORIES = [
    // Place 1: Presidency University Library Steps (3 memories)
    {
      id: "demo-mem-1",
      place_id: "demo-place-presidency",
      author_id: "demo-user-aarav",
      note: "First week of B.Tech. Sat on these exact bottom steps with a cold coffee, didn't know a single soul on campus, and genuinely wondered if I'd survive four years here. Today I just submitted my final project. It gets so much better — trust the slow days.",
      lat: 13.16824,
      lng: 77.53412,
      year: 2022,
      connects: 47,
      tag: "Campus Life",
      unlock_at: "2023-08-14T09:30:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2022-08-14T09:30:00Z"
    },
    {
      id: "demo-mem-2",
      place_id: "demo-place-presidency",
      author_id: "demo-user-sneha",
      note: "Pulled an all-nighter before Cryptography viva right under this lamp post. Met my closest friend here at 2 AM because we both forgot our ID cards. If you're stressed about exams right now, breathe — you're doing fine.",
      lat: 13.16826,
      lng: 77.53415,
      year: 2024,
      connects: 23,
      tag: "Exam Night",
      unlock_at: "2024-05-10T02:15:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2024-05-10T02:15:00Z"
    },
    {
      id: "demo-mem-3",
      place_id: "demo-place-presidency",
      author_id: "demo-user-karthik",
      note: "Watched the monsoon rain roll over Yelahanka from the top step after our hackathon win. Left a little promise here to come back when we're all working in different cities.",
      lat: 13.16821,
      lng: 77.53409,
      year: 2025,
      connects: 11,
      tag: "Monsoon",
      unlock_at: "2025-07-19T17:40:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2025-07-19T17:40:00Z"
    },

    // Place 2: Cubbon Park Old Banyan Bench (3 memories)
    {
      id: "demo-mem-4",
      place_id: "demo-place-cubbon",
      author_id: "demo-user-meera",
      note: "Came here right after resigning from a job that was draining me. Sat under this banyan for three hours listening to the wind and decided to start over. Best decision I ever made.",
      lat: 12.9763,
      lng: 77.5929,
      year: 2021,
      connects: 64,
      tag: "Fresh Start",
      unlock_at: "2022-01-01T08:00:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2021-11-05T07:15:00Z"
    },
    {
      id: "demo-mem-5",
      place_id: "demo-place-cubbon",
      author_id: "demo-user-rohan",
      note: "Brought a sketchbook here every Sunday morning for a whole year. People walk past so fast, but if you sit still for 20 minutes, this tree feels like another world.",
      lat: 12.97632,
      lng: 77.59288,
      year: 2023,
      connects: 31,
      tag: "Slow Morning",
      unlock_at: "2023-09-12T08:30:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2023-09-12T08:30:00Z"
    },
    {
      id: "demo-mem-6",
      place_id: "demo-place-cubbon",
      author_id: "demo-user-ananya",
      note: "Read someone's note here and smiled for the first time all week. Leaving mine so the next person who sits on the left corner knows they're not alone.",
      lat: 12.97628,
      lng: 77.59292,
      year: 2025,
      connects: 14,
      tag: "Kindness",
      unlock_at: "2025-03-04T09:10:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2025-03-04T09:10:00Z"
    },

    // Place 3: Nandi Hills Sunrise Wall (3 memories)
    {
      id: "demo-mem-7",
      place_id: "demo-place-nandi",
      author_id: "demo-user-vikram",
      note: "Rode up at 4:15 AM in freezing fog, couldn't see two feet ahead. Ten minutes later the clouds parted like an ocean. Never skip the early mornings.",
      lat: 13.3702,
      lng: 77.6835,
      year: 2023,
      connects: 52,
      tag: "Sunrise",
      unlock_at: "2023-02-01T06:15:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2023-01-22T06:05:00Z"
    },
    {
      id: "demo-mem-8",
      place_id: "demo-place-nandi",
      author_id: "demo-user-divya",
      note: "Came here alone for my 21st birthday. Thought it would feel lonely, ended up sharing hot chai with three strangers watching the sky turn gold.",
      lat: 13.37022,
      lng: 77.68352,
      year: 2024,
      connects: 19,
      tag: "Solo Trip",
      unlock_at: "2024-06-18T06:20:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2024-06-18T06:20:00Z"
    },
    {
      id: "demo-mem-9",
      place_id: "demo-place-nandi",
      author_id: "demo-user-zaid",
      note: "Still chilly even with a jacket. Worth every minute of the climb — if you're reading this at 6 AM, go grab a masala chai by the gate.",
      lat: 13.37018,
      lng: 77.68348,
      year: 2026,
      connects: 8,
      tag: "Trail Tip",
      unlock_at: "2026-01-10T06:30:00Z",
      photo_url: null,
      is_demo: true,
      created_at: "2026-01-10T06:30:00Z"
    }
  ];

  const DEMO_LINKS = [
    {
      id: "demo-link-1",
      from_memory_id: "demo-mem-1",
      to_memory_id: "demo-mem-2",
      author_id: "demo-user-sneha",
      created_at: "2024-05-10T02:20:00Z"
    },
    {
      id: "demo-link-2",
      from_memory_id: "demo-mem-4",
      to_memory_id: "demo-mem-6",
      author_id: "demo-user-ananya",
      created_at: "2025-03-04T09:15:00Z"
    }
  ];

  const purgeSeedData = () => {
    Object.assign(profileCache, DEMO_PROFILES);
    try {
      ["rtc_local_places", "rtc_local_memories", "rtc_local_links"].forEach((k) => {
        const arr = getLocalItems(k).filter((x) => !String(x.id).startsWith("seed-") && x.place_id !== "seed-place-1");
        localStorage.setItem(k, JSON.stringify(arr));
      });
    } catch (_) {}
  };

  const currentUser = () =>
    cachedSession ? { id: cachedSession.user.id, username: cachedSession.user.email } : null;

  const authMessage = (msg) => {
    const m = String(msg || "").toLowerCase();
    if (m.includes("email not confirmed")) return "Check your email and confirm your account first, then sign in.";
    if (m.includes("invalid login credentials")) return "Wrong email or password.";
    if (m.includes("already registered")) return "That email is already registered. Try signing in.";
    if (m.includes("rate limit")) return "Too many attempts — wait a moment and try again.";
    if (m.includes("fetch") || m.includes("network") || m.includes("connection")) return "Can't reach the server — check your internet connection and try again.";
    return msg || "Something went wrong.";
  };

  const register = async (username, password) => {
    const email = username.includes("@") ? username : `${username}@timebottle.local`;
    if (!supabaseClient) {
      const session = { user: { id: "demo-user-" + uid().slice(0, 8), email } };
      cachedSession = session;
      profileCache[session.user.id] = username;
      try { localStorage.setItem(DEMO_SESSION_KEY, JSON.stringify(session)); } catch (_) {}
      return { id: session.user.id, username: email, needsConfirmation: false };
    }
    const { data, error } = await supabaseClient.auth.signUp({
      email,
      password,
      options: { data: { username }, emailRedirectTo: window.location.origin }
    });
    if (error) throw new Error(authMessage(error.message));
    if (!data.user) throw new Error("Could not create account");
    if (!data.session) {
      lastSignup = { email, password, username };
      return { id: data.user.id, username: email, needsConfirmation: true };
    }
    cachedSession = data.session;
    await ensureProfile(data.user.id, username);
    return { id: data.user.id, username: email, needsConfirmation: false };
  };

  const resendConfirmation = async () => {
    if (!lastSignup) throw new Error("No pending signup found");
    const { error } = await supabaseClient.auth.resend({
      type: "signup",
      email: lastSignup.email,
      options: { emailRedirectTo: window.location.origin }
    });
    if (error) throw new Error(authMessage(error.message));
  };

  const completeSignup = async () => {
    if (!lastSignup) throw new Error("Please sign up first");
    return await login(lastSignup.username, lastSignup.password);
  };

  const ensureProfile = async (id, username) => {
    const { error } = await supabaseClient
      .from("profiles")
      .upsert({ id, username }, { onConflict: "id" })
      .select()
      .maybeSingle();
    if (error && !/already exists|duplicate/i.test(error.message)) {
      console.warn("profile upsert skipped:", error.message);
    }
  };

  const login = async (username, password) => {
    const email = username.includes("@") ? username : `${username}@timebottle.local`;
    if (!supabaseClient) {
      const session = { user: { id: "demo-user-" + uid().slice(0, 8), email } };
      cachedSession = session;
      profileCache[session.user.id] = username;
      try { localStorage.setItem(DEMO_SESSION_KEY, JSON.stringify(session)); } catch (_) {}
      return { id: session.user.id, username: email };
    }
    const { data, error } = await supabaseClient.auth.signInWithPassword({ email, password });
    if (error) throw new Error(authMessage(error.message));
    if (!data.session) throw new Error("Sign in succeeded but no session returned");
    cachedSession = data.session;
    return { id: data.user.id, username: email };
  };

  const logout = async () => {
    cachedSession = null;
    try { localStorage.removeItem(DEMO_SESSION_KEY); } catch (_) {}
    if (supabaseClient) {
      try { await supabaseClient.auth.signOut(); } catch (_) {}
    }
  };

  // ---------- localStorage fallback ----------
  const LOCAL_PLACES_KEY = "rtc_local_places";
  const LOCAL_MEMORIES_KEY = "rtc_local_memories";
  const LOCAL_LINKS_KEY = "rtc_local_links";

  const getLocalItems = (key) => {
    try { return JSON.parse(localStorage.getItem(key) || "[]"); } catch (_) { return []; }
  };
  const getLocalMemories = () => getLocalItems(LOCAL_MEMORIES_KEY);

  const saveLocalItem = (key, item) => {
    try {
      const items = getLocalItems(key);
      items.unshift(item);
      localStorage.setItem(key, JSON.stringify(items));
    } catch (_) {}
  };

  // ---------- profiles ----------
  const getDisplayName = (authorId) =>
    profileCache[authorId] || "Someone";

  const loadProfiles = async () => {
    if (!supabaseClient) return profileCache;
    try {
      const { data, error } = await supabaseClient.from("profiles").select("id, username");
      if (!error && data) data.forEach((p) => (profileCache[p.id] = p.username));
    } catch (_) {}
    return profileCache;
  };

  // ---------- places ----------
  const listPlaces = async () => {
    const local = getLocalItems(LOCAL_PLACES_KEY);
    let remote = [];
    if (supabaseClient) {
      try {
        const { data, error } = await supabaseClient.from("places").select("*").order("created_at", { ascending: false });
        if (!error && data) remote = data;
      } catch (_) {}
    }
    const map = new Map();
    DEMO_PLACES.forEach((p) => map.set(p.id, p));
    local.forEach((p) => map.set(p.id, p));
    remote.forEach((p) => map.set(p.id, { ...map.get(p.id), ...p }));
    return Array.from(map.values());
  };

  const createPlace = async (name, lat, lng) => {
    const newPlace = {
      id: uid(),
      name,
      lat,
      lng,
      created_at: new Date().toISOString()
    };
    saveLocalItem(LOCAL_PLACES_KEY, newPlace);
    if (supabaseClient && currentUser()) {
      try {
        const { data, error } = await supabaseClient.from("places").insert({ name, lat, lng }).select().single();
        if (!error && data) return data;
      } catch (_) {}
    }
    return newPlace;
  };

  const findPlaceNear = (places, lat, lng) => {
    let closest = null, closestDist = Infinity;
    for (const p of places) {
      if (!isFinite(p.lat) || !isFinite(p.lng)) continue;
      const d = Geo.distanceMeters(p.lat, p.lng, lat, lng);
      if (d < closestDist) { closestDist = d; closest = p; }
    }
    const R = CONFIG.PLACE_RADIUS_METERS || CONFIG.UNLOCK_RADIUS_METERS || 100;
    return closest && closestDist <= R ? closest : null;
  };

  // ---------- memories ----------
  const listMemories = async () => {
    const local = getLocalItems(LOCAL_MEMORIES_KEY);
    let remote = [];
    if (supabaseClient) {
      try {
        const { data, error } = await supabaseClient.from("memories").select("*").order("created_at", { ascending: false });
        if (!error && data) remote = data;
      } catch (_) {}
    }
    const map = new Map();
    DEMO_MEMORIES.forEach((m) => map.set(m.id, m));
    local.forEach((m) => map.set(m.id, m));
    remote.forEach((m) => map.set(m.id, { ...map.get(m.id), ...m }));
    return Array.from(map.values()).sort((a, b) =>
      new Date(b.created_at || b.unlock_at) - new Date(a.created_at || a.unlock_at)
    );
  };

  const listMemoriesForPlace = async (placeId) => {
    const all = await listMemories();
    return all
      .filter((m) => m.place_id === placeId)
      .sort((a, b) => a.year - b.year || new Date(a.created_at || 0) - new Date(b.created_at || 0));
  };

  const addMemory = async (payload) => {
    const user = currentUser();
    const authorId = user ? user.id : ("guest-" + uid());
    const authorName = user ? user.username : "You";
    profileCache[authorId] = authorName;

    const row = {
      id: uid(),
      place_id: payload.placeId,
      author_id: authorId,
      note: payload.note || "",
      lat: payload.lat,
      lng: payload.lng,
      year: payload.year || new Date().getFullYear(),
      unlock_at: new Date(payload.unlockAt || Date.now()).toISOString(),
      photo_url: payload.photo || null,
      created_at: new Date().toISOString()
    };

    saveLocalItem(LOCAL_MEMORIES_KEY, row);

    if (supabaseClient && user) {
      try {
        const { data, error } = await supabaseClient.from("memories").insert({
          place_id: row.place_id,
          author_id: row.author_id,
          note: row.note,
          lat: row.lat,
          lng: row.lng,
          year: row.year,
          unlock_at: row.unlock_at,
          photo_url: row.photo_url
        }).select().single();
        if (!error && data) return data;
      } catch (_) {}
    }
    return row;
  };

  // ---------- links ----------
  const addLink = async (fromMemoryId, toMemoryId) => {
    const user = currentUser();
    const authorId = user ? user.id : ("user-" + uid());
    const link = {
      id: uid(),
      from_memory_id: fromMemoryId,
      to_memory_id: toMemoryId,
      author_id: authorId,
      created_at: new Date().toISOString()
    };
    saveLocalItem(LOCAL_LINKS_KEY, link);
    if (supabaseClient && user) {
      try {
        await supabaseClient.from("links").insert({
          from_memory_id: fromMemoryId,
          to_memory_id: toMemoryId,
          author_id: authorId
        });
      } catch (_) {}
    }
    return link;
  };

  const listLinks = async () => {
    const local = getLocalItems(LOCAL_LINKS_KEY);
    let remote = [];
    if (supabaseClient) {
      try {
        const { data, error } = await supabaseClient.from("links").select("*");
        if (!error && data) remote = data;
      } catch (_) {}
    }
    const map = new Map();
    DEMO_LINKS.forEach((l) => map.set(l.id, l));
    local.forEach((l) => map.set(l.id, l));
    remote.forEach((l) => map.set(l.id, l));
    return Array.from(map.values());
  };

  // ---------- connect votes (upvotes / resonance) ----------
  const CONNECT_VOTES_KEY = "rtc_connect_votes";

  const getConnectVotes = () => {
    try { return JSON.parse(localStorage.getItem(CONNECT_VOTES_KEY) || "[]"); } catch { return []; }
  };

  const hasConnectedMemory = (memoryId) => getConnectVotes().includes(memoryId);

  const toggleConnectVote = (memoryId) => {
    const votes = getConnectVotes();
    const idx = votes.indexOf(memoryId);
    let active;
    if (idx >= 0) {
      votes.splice(idx, 1);
      active = false;
    } else {
      votes.push(memoryId);
      active = true;
    }
    try { localStorage.setItem(CONNECT_VOTES_KEY, JSON.stringify(votes)); } catch (_) {}
    return active;
  };

  const getConnectCount = (memory, links = []) => {
    const base = Number(memory.connects || 0);
    const linkedCount = links.filter(
      (l) => l.from_memory_id === memory.id || l.to_memory_id === memory.id
    ).length;
    const userVoted = hasConnectedMemory(memory.id) ? 1 : 0;
    return base + linkedCount + userVoted;
  };

  const isDemoPlace = (placeId) => String(placeId || "").startsWith("demo-");

  // ---------- storage tracking ----------
  const STORAGE_KEY = "rtc_storage_used_bytes";
  // Plan limits in bytes  (free = 500 MB)
  const STORAGE_LIMITS = { free: 500 * 1024 * 1024, explorer: 5 * 1024 * 1024 * 1024, legacy: 50 * 1024 * 1024 * 1024 };
  const PLAN_KEY = "rtc_plan"; // "free" | "explorer" | "legacy"

  const getStorageUsed = () => {
    try { return parseInt(localStorage.getItem(STORAGE_KEY) || "0", 10); } catch { return 0; }
  };

  const getStorageLimit = () => {
    const plan = localStorage.getItem(PLAN_KEY) || "free";
    return STORAGE_LIMITS[plan] || STORAGE_LIMITS.free;
  };

  const getCurrentPlan = () => localStorage.getItem(PLAN_KEY) || "free";

  const setPlan = (plan) => localStorage.setItem(PLAN_KEY, plan);

  const addStorageUsed = (bytes) => {
    try {
      const cur = getStorageUsed();
      localStorage.setItem(STORAGE_KEY, String(cur + bytes));
    } catch (_) {}
  };

  const fmtBytes = (b) => {
    if (b >= 1024 * 1024 * 1024) return (b / (1024 * 1024 * 1024)).toFixed(1) + " GB";
    if (b >= 1024 * 1024) return (b / (1024 * 1024)).toFixed(1) + " MB";
    if (b >= 1024) return (b / 1024).toFixed(0) + " KB";
    return b + " B";
  };

  const checkStorageFor = (file) => {
    const used = getStorageUsed();
    const limit = getStorageLimit();
    if (used + file.size > limit) {
      return { ok: false, used, limit, needed: file.size };
    }
    return { ok: true, used, limit };
  };

  // ---------- uploads (with storage tracking) ----------
  const uploadFile = async (file, folder) => {
    if (supabaseClient) {
      try {
        const path = `${folder}/${uid()}-${file.name.replace(/[^a-zA-Z0-9._-]/g, "_")}`;
        const { data, error } = await supabaseClient.storage.from("capsule-media").upload(path, file, { upsert: false });
        if (!error && data) {
          addStorageUsed(file.size);
          return supabaseClient.storage.from("capsule-media").getPublicUrl(data.path).data.publicUrl;
        }
      } catch (_) {}
    }
    // local preview fallback
    addStorageUsed(file.size);
    return new Promise((resolve) => {
      const reader = new FileReader();
      reader.onload = () => resolve(reader.result);
      reader.readAsDataURL(file);
    });
  };

  return {
    init, register, resendConfirmation, completeSignup, login, logout,
    currentUser, loadProfiles, getDisplayName,
    listPlaces, createPlace, findPlaceNear,
    listMemories, listMemoriesForPlace, addMemory,
    addLink, listLinks,
    hasConnectedMemory, toggleConnectVote, getConnectCount, isDemoPlace,
    uploadFile,
    getStorageUsed, getStorageLimit, getCurrentPlan, setPlan, fmtBytes, checkStorageFor,
    getLocalMemories
  };
})();