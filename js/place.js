const Place = (() => {
  let currentPlace = null;
  let currentMemories = [];
  let allLinks = [];
  let sortMode = "top"; // "top" (most connects first) | "time" (chronological)
  let demoSimulatedHere = false;

  const esc = (s) =>
    String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
    }[c]));

  const R = () => CONFIG.UNLOCK_RADIUS_METERS || 100;

  // A memory is readable when its unlock date has passed AND user is within radius (or demo/own)
  const readable = (m) => {
    const user = Data.currentUser();
    if (user && m.author_id === user.id) return { canOpen: true, mine: true };
    const unlocked = new Date(m.unlock_at).getTime() <= Date.now();
    if (!unlocked) return { canOpen: false, future: true };
    if (demoSimulatedHere) return { canOpen: true, demo: true };
    const loc = Explore.getLocation();
    if (!loc) return { canOpen: false, noLoc: true };
    const dist = Geo.distanceMeters(m.lat, m.lng, loc.lat, loc.lng);
    return { canOpen: dist <= R(), dist };
  };

  const show = async (place) => {
    currentPlace = place;
    sortMode = "top";
    // For demo places, unlock preview by default so the 2-3 memories & top-connect UI show immediately
    demoSimulatedHere = !!(place && (place.is_demo || Data.isDemoPlace(place.id)));
    App.show("place");
    Explore.resize();
    await refresh();
  };

  const refresh = async () => {
    try {
      currentMemories = await Data.listMemoriesForPlace(currentPlace.id);
      try { allLinks = await Data.listLinks(); } catch (_) { allLinks = []; }
      render();
    } catch (e) {
      UI.showToast(e.message, true);
    }
  };

  const placeDistance = () => {
    if (demoSimulatedHere) return 18;
    const loc = Explore.getLocation();
    if (!loc || !isFinite(currentPlace.lat) || !isFinite(currentPlace.lng)) return null;
    return Geo.distanceMeters(currentPlace.lat, currentPlace.lng, loc.lat, loc.lng);
  };

  // ---------- RENDER ----------
  const render = () => {
    const body = document.getElementById("place-body");
    const people = new Set(currentMemories.map((m) => m.author_id)).size;
    const totalConnects = currentMemories.reduce(
      (sum, m) => sum + Data.getConnectCount(m, allLinks),
      0
    );

    body.innerHTML = `
      ${renderHeader(people, totalConnects)}
      ${renderProximityBanner()}
      ${renderStoryTrail()}
      ${renderPeople()}
      ${renderConnectedStories()}
      ${renderLeaveBtn()}
    `;
    bindEvents();
  };

  // ---------- HEADER ----------
  const renderHeader = (people, totalConnects) => {
    const isDemo = currentPlace && (currentPlace.is_demo || Data.isDemoPlace(currentPlace.id));
    return `
      <div class="place-header">
        ${isDemo ? `<div class="demo-pill">✨ Demo Spot · ${currentMemories.length} Memories</div>` : ""}
        <h1 class="place-name">${esc(currentPlace.name)}</h1>
        <p class="place-subtitle">${people > 0 ? "People were here before you." : "No traces yet. Be the first."}</p>
        ${people > 0 ? `
          <div class="place-metrics">
            <span class="pm-chip">👥 ${people} ${people === 1 ? "person" : "people"}</span>
            <span class="pm-chip">📝 ${currentMemories.length} ${currentMemories.length === 1 ? "memory" : "memories"}</span>
            <span class="pm-chip accent">🤝 ${totalConnects} connects</span>
          </div>` : ""}
      </div>`;
  };

  // ---------- PROXIMITY BANNER ----------
  const renderProximityBanner = () => {
    const isDemo = currentPlace && (currentPlace.is_demo || Data.isDemoPlace(currentPlace.id));
    if (demoSimulatedHere) {
      return `
        <div class="prox-banner here">
          <span class="prox-icon">✨</span>
          <div class="prox-text">
            <b>${isDemo ? "Demo Preview Active — Standing within 18m" : "You're here. Someone was here before you."}</b>
            <span>Showing unlocked memories at this spot, ranked by most connects first.</span>
            <div class="px-actions">
              <button class="btn btn-sm btn-ghost" id="demo-lock-toggle">🔒 Test 100m Geofence Lock</button>
            </div>
          </div>
        </div>`;
    }

    const d = placeDistance();
    if (d == null) return `
      <div class="prox-banner wait">
        <span class="prox-icon">📍</span>
        <div class="prox-text">
          <b>Content is locked to this spot.</b>
          <span>Memories only unlock when you physically stand within ${R()}m.</span>
          <div class="px-actions">
            <button class="btn btn-sm btn-primary" id="prox-locate">◎ Find my location</button>
            <button class="btn btn-sm btn-ghost" id="demo-unlock-toggle">✨ Demo: Stand here</button>
          </div>
        </div>
      </div>`;
    if (d <= R()) return `
      <div class="prox-banner here">
        <span class="prox-icon">✨</span>
        <div class="prox-text">
          <b>You're here. Someone was here before you.</b>
          <span>You're ${Math.round(d)}m away — memories are unlocked.</span>
        </div>
      </div>`;
    return `
      <div class="prox-banner away">
        <span class="prox-icon">🔒</span>
        <div class="prox-text">
          <b>${d <= 500 ? `A trace is nearby — ${Math.round(d)}m away.` : `You are ${Geo.fmtDistance(d)} away.`}</b>
          <span>Walk within ${R()}m of this spot to unlock the memories.</span>
          <div class="px-actions">
            <button class="btn btn-sm btn-ghost" id="prox-locate">◎ Refresh GPS</button>
            <button class="btn btn-sm btn-primary" id="demo-unlock-toggle">✨ Demo: Stand here</button>
          </div>
        </div>
      </div>`;
  };

  // ---------- STORY CARDS (Most Connected First + Best UI Card Design) ----------
  const renderStoryTrail = () => {
    if (!currentMemories.length) return `
      <section class="place-section">
        <div class="section-head"><h2>Stories</h2></div>
        <div class="empty-state">
          <div class="empty-icon">🌱</div>
          <p>No traces here yet.<br>Be the first to leave something.</p>
        </div>
      </section>`;

    const enriched = currentMemories.map((m) => ({
      ...m,
      _connects: Data.getConnectCount(m, allLinks),
      _voted: Data.hasConnectedMemory(m.id)
    }));

    const topConnects = Math.max(...enriched.map((m) => m._connects));
    const topId = enriched.find((m) => m._connects === topConnects && topConnects > 0)?.id;

    const sorted = [...enriched].sort((a, b) => {
      if (sortMode === "top") {
        return b._connects - a._connects || a.year - b.year;
      }
      return a.year - b.year || b._connects - a._connects;
    });

    const items = sorted.map((m, idx) => {
      const st = readable(m);
      const author = Data.getDisplayName(m.author_id);
      const initial = (author || "S")[0].toUpperCase();
      const isTop = m.id === topId;

      if (st.canOpen) {
        return `
          <article class="memory-card ${isTop ? "is-top" : ""}">
            <div class="mc-top-row">
              <div class="mc-author">
                <div class="mc-avatar ${isTop ? "top" : ""}">${esc(initial)}</div>
                <div class="mc-author-info">
                  <div class="mc-name-row">
                    <span class="mc-name">${esc(author)}</span>
                    <span class="mc-year-pill">${m.year}</span>
                  </div>
                  <div class="mc-sub">
                    ${isTop ? `<span class="mc-top-badge">🔥 #1 Most Connected</span>` : `<span class="mc-rank">#${idx + 1} at this spot</span>`}
                    ${m.tag ? `<span class="mc-tag">${esc(m.tag)}</span>` : ""}
                  </div>
                </div>
              </div>
              <button
                class="upvote-pill ${m._voted ? "active" : ""}"
                data-vote-id="${m.id}"
                title="I felt this too — Connect / Upvote"
                aria-pressed="${m._voted}"
              >
                <span class="up-icon">🤝</span>
                <span class="up-count">${m._connects}</span>
              </button>
            </div>

            <blockquote class="mc-quote">“${esc(m.note)}”</blockquote>

            ${m.photo_url ? `<img class="mc-photo" src="${esc(m.photo_url)}" alt="Memory photo" />` : ""}

            <div class="mc-footer">
              <span class="mc-felt-text">
                ${m._connects} ${m._connects === 1 ? "person" : "people"} connected with this
              </span>
              <button class="btn btn-ghost btn-sm connect-btn" data-id="${m.id}">
                ✍️ Connect my story
              </button>
            </div>
          </article>`;
      }

      if (st.future) {
        const d = Geo.daysUntil(m.unlock_at);
        return `
          <article class="memory-card locked">
            <div class="mc-top-row">
              <div class="mc-author">
                <div class="mc-avatar locked">⏳</div>
                <div class="mc-author-info">
                  <div class="mc-name-row">
                    <span class="mc-name">${esc(author)}</span>
                    <span class="mc-year-pill">${m.year}</span>
                  </div>
                  <div class="mc-sub"><span class="mc-rank">Time-sealed capsule</span></div>
                </div>
              </div>
              <span class="upvote-pill readonly">🤝 ${m._connects}</span>
            </div>
            <div class="mc-locked-box">
              <span>⏳</span>
              <span>Sealed in time — opens in <b>${d} day${d === 1 ? "" : "s"}</b></span>
            </div>
          </article>`;
      }

      const dist = st.dist != null ? `${Math.round(st.dist)}m away` : "Location unknown";
      return `
        <article class="memory-card locked">
          <div class="mc-top-row">
            <div class="mc-author">
              <div class="mc-avatar locked">🔒</div>
              <div class="mc-author-info">
                <div class="mc-name-row">
                  <span class="mc-name">${esc(author)}</span>
                  <span class="mc-year-pill">${m.year}</span>
                </div>
                <div class="mc-sub">
                  ${isTop ? `<span class="mc-top-badge">🔥 #1 Most Connected</span>` : `<span class="mc-rank">#${idx + 1} at this spot</span>`}
                </div>
              </div>
            </div>
            <span class="upvote-pill readonly">🤝 ${m._connects}</span>
          </div>
          <div class="mc-locked-box">
            <span>🔒</span>
            <span>Walk within ${R()}m to unlock this memory — <b>${dist}</b></span>
          </div>
        </article>`;
    }).join("");

    return `
      <section class="place-section">
        <div class="section-head-row">
          <div class="section-head">
            <h2>Memories Here</h2>
            <p>${sortMode === "top" ? "Ranked by most connects first — what resonated most at this spot." : "Ordered chronologically from earliest to latest."}</p>
          </div>
          <div class="sort-pills" role="tablist" aria-label="Sort memories">
            <button class="sort-pill ${sortMode === "top" ? "active" : ""}" data-sort="top">🔥 Most Connected</button>
            <button class="sort-pill ${sortMode === "time" ? "active" : ""}" data-sort="time">🕰️ Timeline</button>
          </div>
        </div>
        <div class="memory-cards-list">${items}</div>
      </section>`;
  };

  // ---------- PEOPLE ----------
  const renderPeople = () => {
    if (!currentMemories.length) return "";
    const peopleMap = new Map();
    currentMemories.forEach((m) => {
      const p = peopleMap.get(m.author_id) || { name: Data.getDisplayName(m.author_id), years: [], count: 0 };
      p.years.push(m.year);
      p.count++;
      peopleMap.set(m.author_id, p);
    });

    const cards = Array.from(peopleMap.values()).map((p) => {
      const yearSpan = p.years.length > 1
        ? `${Math.min(...p.years)} → ${Math.max(...p.years)}`
        : `${p.years[0]}`;
      const initial = (p.name || "S")[0].toUpperCase();
      return `
        <div class="person-pill">
          <div class="person-avatar">${esc(initial)}</div>
          <div class="person-info">
            <div class="person-name">${esc(p.name)}</div>
            <div class="person-meta">${p.count} trace${p.count === 1 ? "" : "s"} · ${yearSpan}</div>
          </div>
        </div>`;
    }).join("");

    return `
      <section class="place-section">
        <div class="section-head">
          <h2>People</h2>
          <p>Who was here before you.</p>
        </div>
        <div class="people-row">${cards}</div>
      </section>`;
  };

  // ---------- CONNECTED STORIES (Find someone like you) ----------
  const renderConnectedStories = () => {
    const pairs = [];

    allLinks.forEach((l) => {
      const from = currentMemories.find((m) => m.id === l.from_memory_id);
      const to = currentMemories.find((m) => m.id === l.to_memory_id);
      if (from && to && readable(from).canOpen && readable(to).canOpen) {
        pairs.push({ earlier: from.year <= to.year ? from : to, later: from.year <= to.year ? to : from });
      }
    });

    if (!pairs.length) return "";

    const pairsHtml = pairs.map((p) => `
      <div class="connection-card">
        <div class="connection-label">Same place. Same feeling. Different time.</div>
        <div class="connection-thread">
          <div class="ct-entry">
            <div class="ct-year">${p.earlier.year}</div>
            <div class="ct-author">${esc(Data.getDisplayName(p.earlier.author_id))}</div>
            <div class="ct-quote">"${esc(p.earlier.note)}"</div>
          </div>
          <div class="ct-connector">
            <div class="ct-dot"></div>
            <div class="ct-vline"></div>
            <div class="ct-dot"></div>
          </div>
          <div class="ct-entry highlight">
            <div class="ct-year">${p.later.year}</div>
            <div class="ct-author">${esc(Data.getDisplayName(p.later.author_id))}</div>
            <div class="ct-quote">"${esc(p.later.note)}"</div>
          </div>
        </div>
        <div class="connection-footer">They never met. They're part of the same story now.</div>
      </div>`).join("");

    return `
      <section class="place-section">
        <div class="section-head">
          <h2>Connected Stories</h2>
          <p>Memories that met across time through a shared feeling.</p>
        </div>
        ${pairsHtml}
      </section>`;
  };

  // ---------- LEAVE TRACE BUTTON ----------
  const renderLeaveBtn = () => `
    <div class="place-leave-wrap">
      <button class="btn btn-primary btn-full" id="place-leave">✍️ Leave a trace here</button>
      <p class="leave-note">Your trace will be pinned to your exact GPS location and locked until someone walks here.</p>
    </div>`;

  // ---------- EVENTS ----------
  const bindEvents = () => {
    const leaveBtn = document.getElementById("place-leave");
    if (leaveBtn) leaveBtn.addEventListener("click", () => App.startLeave({ place: currentPlace }));

    const locateBtn = document.getElementById("prox-locate");
    if (locateBtn) locateBtn.addEventListener("click", async () => {
      UI.showToast("Finding your location…", false, true);
      try {
        const loc = await Geo.getCurrentPosition();
        demoSimulatedHere = false;
        Explore.setUserLocation(loc, false);
        UI.hideToast();
        render();
      } catch (e) {
        UI.hideToast();
        UI.showToast(e.message, true);
      }
    });

    const demoUnlockBtn = document.getElementById("demo-unlock-toggle");
    if (demoUnlockBtn) demoUnlockBtn.addEventListener("click", () => {
      demoSimulatedHere = true;
      render();
      UI.showToast("Demo: Standing at this spot — memories unlocked!");
    });

    const demoLockBtn = document.getElementById("demo-lock-toggle");
    if (demoLockBtn) demoLockBtn.addEventListener("click", () => {
      demoSimulatedHere = false;
      render();
      UI.showToast("Testing 100m geofence lock");
    });

    document.querySelectorAll(".sort-pill").forEach((btn) => {
      btn.addEventListener("click", () => {
        sortMode = btn.dataset.sort || "top";
        render();
      });
    });

    document.querySelectorAll(".upvote-pill[data-vote-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.voteId;
        const active = Data.toggleConnectVote(id);
        render();
        UI.showToast(active ? "🤝 Connected with this memory" : "Removed connect");
      });
    });

    document.querySelectorAll(".connect-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const m = currentMemories.find((x) => x.id === btn.dataset.id);
        if (!m) return;
        App.startLeave({
          place: currentPlace,
          reply: { id: m.id, author: Data.getDisplayName(m.author_id), preview: m.note, year: m.year }
        });
      });
    });
  };

  return { show, refresh };
})();
