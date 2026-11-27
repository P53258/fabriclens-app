code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <meta name="theme-color" content="#05070d">
    <title>FabricLens Pro — Multi-Tenant Textile Catalog</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/lucide@latest"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --bg-obsidian: #05070d;
            --card-glass: rgba(15, 23, 42, 0.65);
            --border-glass: rgba(255, 255, 255, 0.08);
            --cyan-glow: #06b6d4;
            --indigo-glow: #6366f1;
        }
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: var(--bg-obsidian);
            background-image: 
                radial-gradient(circle at 15% 15%, rgba(6, 182, 212, 0.08) 0%, transparent 45%),
                radial-gradient(circle at 85% 85%, rgba(99, 102, 241, 0.08) 0%, transparent 45%);
            color: #f8fafc;
            min-height: 100vh;
            overflow-x: hidden;
        }
        .font-mono-code { font-family: 'JetBrains Mono', monospace; }
        .glass-panel {
            background: var(--card-glass);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border: 1px solid var(--border-glass);
        }
        .btn-cyan {
            background: linear-gradient(135deg, #06b6d4, #0284c7);
            box-shadow: 0 4px 20px -2px rgba(6, 182, 212, 0.35);
            transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .btn-cyan:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 25px -1px rgba(6, 182, 212, 0.5);
        }
        .btn-cyan:active { transform: scale(0.98); }
        
        .fabric-card {
            transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
        }
        .fabric-card:hover {
            transform: translateY(-3px);
            border-color: rgba(6, 182, 212, 0.35);
            box-shadow: 0 12px 30px -10px rgba(0, 0, 0, 0.6);
        }
        @keyframes scanLine {
            0%, 100% { top: 10%; opacity: 0.3; }
            50% { top: 88%; opacity: 1; }
        }
        .scanner-laser {
            position: absolute;
            left: 5%;
            width: 90%;
            height: 2px;
            background: linear-gradient(90deg, transparent, #22d3ee, transparent);
            box-shadow: 0 0 12px #22d3ee;
            animation: scanLine 2.4s infinite ease-in-out;
        }
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: #05070d; }
        ::-webkit-scrollbar-thumb { background: #1e293b; border-radius: 3px; }
        ::-webkit-scrollbar-thumb:hover { background: #334155; }
    </style>
</head>
<body class="antialiased selection:bg-cyan-500/30 selection:text-cyan-200">

    <!-- Toast Notification Container -->
    <div id="toast-container" class="fixed top-4 right-4 z-50 flex flex-col gap-2 pointer-events-none"></div>

    <!-- ==================== 1. GROUP ACCESS PORTAL ==================== -->
    <div id="auth-screen" class="min-h-screen flex items-center justify-center p-4">
        <div class="glass-panel w-full max-w-md rounded-3xl p-7 sm:p-9 shadow-2xl relative overflow-hidden">
            <div class="absolute -top-24 -right-24 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
            
            <div class="flex items-center justify-between gap-3 mb-6">
                <div class="flex items-center gap-3">
                    <div class="w-11 h-11 rounded-2xl bg-gradient-to-br from-cyan-400 to-indigo-600 flex items-center justify-center shadow-lg shadow-cyan-500/20">
                        <i data-lucide="layers" class="w-6 h-6 text-white"></i>
                    </div>
                    <div>
                        <h1 class="text-xl font-extrabold tracking-tight text-white">FabricLens <span class="text-cyan-400">Pro</span></h1>
                        <p class="text-xs text-slate-400">Pattern Scanner & Real-Time Sync</p>
                    </div>
                </div>
                <button type="button" onclick="openConfigModal()" title="Firebase Cloud Settings" class="p-2.5 rounded-xl bg-slate-900/90 hover:bg-slate-800 border border-slate-700/80 text-slate-300 hover:text-cyan-300 transition">
                    <i data-lucide="database" class="w-4 h-4"></i>
                </button>
            </div>

            <!-- Live Sync Mode Banner -->
            <div id="mode-status-banner" class="mb-5 px-3.5 py-2.5 rounded-2xl border text-xs flex items-center justify-between gap-2 bg-amber-500/10 border-amber-500/30 text-amber-200">
                <div class="flex items-center gap-2">
                    <span id="mode-dot" class="w-2 h-2 rounded-full bg-amber-400"></span>
                    <span id="mode-text">Local Demo Mode (Same Browser Only)</span>
                </div>
                <button type="button" onclick="openConfigModal()" class="underline font-semibold text-cyan-300 hover:text-cyan-200 shrink-0">
                    Connect Cloud
                </button>
            </div>

            <!-- Tabs -->
            <div class="grid grid-cols-2 gap-1.5 p-1 bg-slate-950/70 rounded-xl border border-slate-800/80 mb-6">
                <button type="button" id="tab-join" onclick="switchAuthTab('join')" class="py-2 text-xs font-semibold rounded-lg bg-slate-800 text-white shadow transition">
                    Join Group
                </button>
                <button type="button" id="tab-create" onclick="switchAuthTab('create')" class="py-2 text-xs font-semibold rounded-lg text-slate-400 hover:text-white transition">
                    Create Group (Host)
                </button>
            </div>

            <!-- Join Form -->
            <form id="form-join" onsubmit="handleJoinGroup(event)" class="space-y-4">
                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Your Name</label>
                    <input type="text" id="join-username" required placeholder="e.g., Rahul Sharma" class="w-full px-3.5 py-2.5 bg-slate-950/80 border border-slate-800 rounded-xl text-sm text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 transition">
                </div>
                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Group Name / ID</label>
                    <input type="text" id="join-groupid" required placeholder="e.g., SuratMill-A1" class="w-full px-3.5 py-2.5 bg-slate-950/80 border border-slate-800 rounded-xl text-sm text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 transition">
                </div>
                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Access PIN</label>
                    <input type="password" id="join-pin" required placeholder="••••" class="w-full px-3.5 py-2.5 bg-slate-950/80 border border-slate-800 rounded-xl text-sm text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 font-mono-code tracking-widest transition">
                </div>
                <button type="submit" id="btn-join-submit" class="w-full btn-cyan py-3 rounded-xl font-semibold text-sm text-white flex items-center justify-center gap-2 mt-2">
                    <span>Enter Workspace</span>
                    <i data-lucide="arrow-right" class="w-4 h-4"></i>
                </button>
            </form>

            <!-- Create Form -->
            <form id="form-create" onsubmit="handleCreateGroup(event)" class="space-y-4 hidden">
                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Host Name</label>
                    <input type="text" id="create-username" required placeholder="e.g., Pravin (Admin)" class="w-full px-3.5 py-2.5 bg-slate-950/80 border border-slate-800 rounded-xl text-sm text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 transition">
                </div>
                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Create Group Name</label>
                    <input type="text" id="create-groupid" required placeholder="e.g., ClassicShirts2026" class="w-full px-3.5 py-2.5 bg-slate-950/80 border border-slate-800 rounded-xl text-sm text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 transition">
                </div>
                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Set Security PIN</label>
                    <input type="text" id="create-pin" required placeholder="e.g., 4589" class="w-full px-3.5 py-2.5 bg-slate-950/80 border border-slate-800 rounded-xl text-sm text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 font-mono-code transition">
                </div>
                <button type="submit" id="btn-create-submit" class="w-full btn-cyan py-3 rounded-xl font-semibold text-sm text-white flex items-center justify-center gap-2 mt-2">
                    <i data-lucide="shield-check" class="w-4 h-4"></i>
                    <span>Launch Host Workspace</span>
                </button>
            </form>

            <div class="mt-6 pt-4 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-slate-500">
                <span class="flex items-center gap-1.5"><span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span> Auto-Login Enabled</span>
                <span>4x4 Grid + Pattern Edge Lens</span>
            </div>
        </div>
    </div>

    <!-- ==================== 2. MAIN WORKSPACE ==================== -->
    <div id="app-screen" class="hidden min-h-screen flex flex-col">
        
        <!-- Top Navigation Bar -->
        <header class="sticky top-0 z-30 glass-panel border-b border-slate-800/90 px-4 sm:px-6 py-3">
            <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
                <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-cyan-400 to-indigo-600 flex items-center justify-center">
                        <i data-lucide="layers" class="w-5 h-5 text-white"></i>
                    </div>
                    <div>
                        <div class="flex items-center gap-2">
                            <span id="header-group-name" class="font-bold text-sm sm:text-base text-white tracking-tight">Group</span>
                            <span id="header-role-badge" class="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-cyan-500/15 text-cyan-300 border border-cyan-500/30">HOST</span>
                            <span id="header-sync-pill" class="text-[10px] font-mono-code px-2 py-0.5 rounded-full bg-amber-500/15 text-amber-300 border border-amber-500/30">LOCAL</span>
                        </div>
                        <p class="text-[11px] text-slate-400 font-mono-code">PIN: <span id="header-group-pin">••••</span> • <span id="header-user-name">User</span></p>
                    </div>
                </div>

                <div class="flex items-center gap-2">
                    <button type="button" onclick="openConfigModal()" title="Cloud Config" class="p-2 rounded-xl bg-slate-900 hover:bg-slate-800 border border-slate-800 text-slate-300 transition">
                        <i data-lucide="database" class="w-4 h-4"></i>
                    </button>

                    <button type="button" onclick="openLensModal()" class="px-3 py-2 rounded-xl bg-indigo-500/15 hover:bg-indigo-500/25 border border-indigo-500/30 text-indigo-300 text-xs font-semibold flex items-center gap-1.5 transition">
                        <i data-lucide="scan-line" class="w-4 h-4"></i>
                        <span class="hidden sm:inline">Pattern Lens</span>
                    </button>

                    <button type="button" id="btn-upload-trigger" onclick="openUploadModal()" class="btn-cyan px-3.5 py-2 rounded-xl text-white text-xs font-semibold flex items-center gap-1.5">
                        <i data-lucide="plus" class="w-4 h-4"></i>
                        <span>Upload Fabric</span>
                    </button>

                    <button type="button" onclick="toggleMembersDrawer(true)" class="px-3 py-2 rounded-xl bg-slate-800/90 hover:bg-slate-700 border border-slate-700 text-slate-200 text-xs font-semibold flex items-center gap-1.5 transition">
                        <i data-lucide="users" class="w-4 h-4 text-cyan-400"></i>
                        <span id="member-count-badge">1</span>
                    </button>

                    <button type="button" onclick="handleSignOut()" title="Sign Out / Switch Group" class="p-2 rounded-xl bg-slate-900 hover:bg-rose-500/20 border border-slate-800 hover:border-rose-500/40 text-slate-400 hover:text-rose-300 transition">
                        <i data-lucide="log-out" class="w-4 h-4"></i>
                    </button>
                </div>
            </div>
        </header>

        <!-- Search & Filter Bar -->
        <div class="max-w-7xl w-full mx-auto px-4 sm:px-6 pt-5 pb-2">
            <div class="flex flex-col sm:flex-row gap-3 items-stretch sm:items-center justify-between">
                <div class="relative flex-1 max-w-md">
                    <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2"></i>
                    <input type="text" id="search-input" oninput="renderGallery()" placeholder="Search fabric code, weave, checks, stripes, or date..." class="w-full pl-10 pr-4 py-2.5 bg-slate-900/80 border border-slate-800 rounded-xl text-xs sm:text-sm text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 transition">
                </div>
                <div class="flex items-center gap-2 overflow-x-auto pb-1 sm:pb-0">
                    <span id="lens-filter-pill" class="hidden items-center gap-1.5 px-3 py-1.5 rounded-lg bg-cyan-500/20 border border-cyan-500/40 text-cyan-300 text-xs font-medium">
                        <span id="lens-filter-label">Pattern Match Active</span>
                        <button type="button" onclick="clearLensFilter()" class="hover:text-white"><i data-lucide="x" class="w-3.5 h-3.5"></i></button>
                    </span>
                    <span class="text-xs text-slate-400 font-mono-code" id="catalog-stats">0 Fabrics</span>
                </div>
            </div>
        </div>

        <!-- Fabric Catalog Grid -->
        <main class="max-w-7xl w-full mx-auto px-4 sm:px-6 py-4 flex-1">
            <div id="fabric-grid" class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-3.5 sm:gap-5"></div>

            <div id="empty-state" class="hidden flex-col items-center justify-center py-20 text-center">
                <div class="w-16 h-16 rounded-2xl bg-slate-900 border border-slate-800 flex items-center justify-center mb-4 text-slate-500">
                    <i data-lucide="image-off" class="w-8 h-8"></i>
                </div>
                <h3 class="text-base font-bold text-slate-200">No Fabric Samples Yet</h3>
                <p class="text-xs text-slate-400 max-w-xs mt-1">Hosts can upload compressed fabric swatches with shirt pattern tags and visual signatures for real-time team sync.</p>
            </div>
        </main>
    </div>

    <!-- ==================== 3. UPLOAD FABRIC MODAL ==================== -->
    <div id="upload-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-black/75 backdrop-blur-sm">
        <div class="glass-panel w-full max-w-md rounded-3xl p-6 shadow-2xl border border-slate-700/80">
            <div class="flex items-center justify-between mb-4">
                <h2 class="text-base font-bold text-white flex items-center gap-2">
                    <i data-lucide="upload-cloud" class="w-5 h-5 text-cyan-400"></i>
                    <span>Add Fabric & Shirt Pattern</span>
                </h2>
                <button type="button" onclick="closeUploadModal()" class="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800">
                    <i data-lucide="x" class="w-4 h-4"></i>
                </button>
            </div>

            <form onsubmit="handleUploadFabric(event)" class="space-y-4">
                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Select or Capture Photo (Auto-Compressed &lt;150KB)</label>
                    <input type="file" id="fabric-file" accept="image/*" required onchange="previewCompressedImage(event)" class="w-full text-xs text-slate-300 file:mr-3 file:py-2 file:px-3.5 file:rounded-xl file:border-0 file:text-xs file:font-semibold file:bg-cyan-500/20 file:text-cyan-300 hover:file:bg-cyan-500/30 bg-slate-950/70 border border-slate-800 rounded-xl p-1.5">
                    <div id="upload-preview-box" class="hidden mt-3 relative rounded-xl overflow-hidden border border-slate-800 h-36 bg-slate-950">
                        <img id="upload-preview-img" class="w-full h-full object-cover" alt="Preview">
                        <span id="compression-badge" class="absolute bottom-2 right-2 text-[10px] font-mono-code bg-black/80 text-emerald-400 px-2 py-0.5 rounded-md border border-emerald-500/30">Compressed</span>
                    </div>
                </div>

                <div>
                    <label class="block text-xs font-medium text-slate-300 mb-1.5">Fabric Name / Quality Code</label>
                    <input type="text" id="fabric-name" required placeholder="e.g., Oxford Check Shirt #208" class="w-full px-3.5 py-2.5 bg-slate-950/80 border border-slate-800 rounded-xl text-sm text-white focus:outline-none focus:border-cyan-500">
                </div>

                <div class="grid grid-cols-2 gap-3">
                    <div>
                        <label class="block text-xs font-medium text-slate-300 mb-1.5">Pattern / Weave Tags</label>
                        <input type="text" id="fabric-tags" placeholder="Checks, Stripes, Print" class="w-full px-3.5 py-2 bg-slate-950/80 border border-slate-800 rounded-xl text-xs text-white focus:outline-none focus:border-cyan-500">
                    </div>
                    <div>
                        <label class="block text-xs font-medium text-slate-300 mb-1.5">Entry Date</label>
                        <input type="date" id="fabric-date" required class="w-full px-3.5 py-2 bg-slate-950/80 border border-slate-800 rounded-xl text-xs text-white focus:outline-none focus:border-cyan-500">
                    </div>
                </div>

                <button type="submit" id="btn-publish-fabric" class="w-full btn-cyan py-2.5 rounded-xl text-sm font-semibold text-white">
                    Publish to Group Catalog
                </button>
            </form>
        </div>
    </div>

    <!-- ==================== 4. GROUP MEMBERS DRAWER ==================== -->
    <div id="members-drawer" class="fixed inset-0 z-50 hidden justify-end bg-black/70 backdrop-blur-xs">
        <div class="glass-panel w-full max-w-sm h-full p-6 flex flex-col border-l border-slate-800 shadow-2xl">
            <div class="flex items-center justify-between pb-4 border-b border-slate-800">
                <div>
                    <h2 class="text-base font-bold text-white">Group Members</h2>
                    <p class="text-xs text-slate-400">Real-time role & access control</p>
                </div>
                <button type="button" onclick="toggleMembersDrawer(false)" class="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800">
                    <i data-lucide="x" class="w-5 h-5"></i>
                </button>
            </div>

            <div id="members-list" class="flex-1 overflow-y-auto py-4 space-y-2.5"></div>

            <div class="pt-3 border-t border-slate-800 text-[11px] text-slate-400">
                Removing a member revokes their saved session immediately. Sole-host protection is active.
            </div>
        </div>
    </div>

    <!-- ==================== 5. PATTERN & FABRIC LENS MODAL ==================== -->
    <div id="lens-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-black/80 backdrop-blur-md">
        <div class="glass-panel w-full max-w-md rounded-3xl p-6 border border-cyan-500/30 shadow-2xl">
            <div class="flex items-center justify-between mb-4">
                <h2 class="text-base font-bold text-white flex items-center gap-2">
                    <i data-lucide="aperture" class="w-5 h-5 text-cyan-400"></i>
                    <span>Shirt Design & Pattern Lens</span>
                </h2>
                <button type="button" onclick="closeLensModal()" class="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800">
                    <i data-lucide="x" class="w-4 h-4"></i>
                </button>
            </div>

            <div class="relative rounded-2xl overflow-hidden bg-slate-950 border border-slate-800 aspect-video mb-3 flex items-center justify-center">
                <video id="lens-video" autoplay playsinline class="w-full h-full object-cover"></video>
                <div class="scanner-laser"></div>
                <div class="absolute inset-4 border border-dashed border-cyan-400/40 rounded-xl pointer-events-none grid grid-cols-4 grid-rows-4">
                    <div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div>
                    <div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div>
                    <div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div>
                    <div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div><div class="border border-cyan-400/10"></div>
                </div>
            </div>

            <p class="text-xs text-slate-400 mb-3 text-center">Analyzes 4x4 spatial layout, stripes/checks edge contrast, and color distribution across shirt designs.</p>

            <div class="mb-4">
                <label class="block text-[11px] font-medium text-slate-300 mb-1">Or Match Against a Reference Photo / Swatch Image:</label>
                <input type="file" id="lens-ref-file" accept="image/*" onchange="handleLensReferenceImage(event)" class="w-full text-[11px] text-slate-300 file:mr-2.5 file:py-1.5 file:px-3 file:rounded-lg file:border-0 file:text-[11px] file:font-semibold file:bg-indigo-500/20 file:text-indigo-300 hover:file:bg-indigo-500/30 bg-slate-950/70 border border-slate-800 rounded-xl p-1">
            </div>

            <button type="button" onclick="captureAndMatchLens()" class="w-full btn-cyan py-3 rounded-xl text-sm font-semibold text-white flex items-center justify-center gap-2">
                <i data-lucide="search" class="w-4 h-4"></i>
                <span>Scan Pattern & Rank Matches</span>
            </button>
        </div>
    </div>

    <!-- ==================== 6. FIREBASE CLOUD CONFIG MODAL ==================== -->
    <div id="config-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-black/80 backdrop-blur-md">
        <div class="glass-panel w-full max-w-lg rounded-3xl p-6 border border-slate-700/80 shadow-2xl">
            <div class="flex items-center justify-between mb-3">
                <h2 class="text-base font-bold text-white flex items-center gap-2">
                    <i data-lucide="database" class="w-5 h-5 text-cyan-400"></i>
                    <span>Multi-Device Firestore Sync Setup</span>
                </h2>
                <button type="button" onclick="closeConfigModal()" class="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800">
                    <i data-lucide="x" class="w-4 h-4"></i>
                </button>
            </div>

            <p class="text-xs text-slate-400 mb-3 leading-relaxed">
                Paste your Firebase Web App <span class="text-slate-200 font-semibold">firebaseConfig</span> JSON below so teammates on different phones or browsers see every host upload in real time.
            </p>

            <textarea id="firebase-config-input" rows="7" placeholder='{
  "apiKey": "AIza...",
  "authDomain": "your-app.firebaseapp.com",
  "projectId": "your-app-id",
  "storageBucket": "your-app.appspot.com",
  "messagingSenderId": "123456789",
  "appId": "1:123456789:web:abcdef"
}' class="w-full p-3 bg-slate-950/90 border border-slate-800 rounded-xl text-xs text-cyan-200 font-mono-code focus:outline-none focus:border-cyan-500 mb-3"></textarea>

            <div class="p-3 rounded-xl bg-slate-900/90 border border-slate-800 text-[11px] text-slate-400 mb-4">
                <strong class="text-slate-200">Firestore Rules Tip:</strong> In Firebase Console &gt; Firestore Database &gt; Rules, allow read/write during testing if needed: <code class="text-cyan-300">allow read, write: if true;</code>
            </div>

            <div class="flex items-center justify-between gap-2">
                <button type="button" onclick="resetFirebaseConfig()" class="px-3.5 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-semibold transition">
                    Use Local Demo Mode
                </button>
                <button type="button" onclick="saveFirebaseConfig()" class="btn-cyan px-4 py-2.5 rounded-xl text-white text-xs font-semibold">
                    Save & Connect Cloud
                </button>
            </div>
        </div>
    </div>

    <!-- ==================== APPLICATION LOGIC ==================== -->
    <script type="module">
        import { initializeApp, deleteApp, getApps } from "https://www.gstatic.com/firebasejs/11.6.1/firebase-app.js";
        import { getAuth, signInAnonymously } from "https://www.gstatic.com/firebasejs/11.6.1/firebase-auth.js";
        import { getFirestore, doc, setDoc, getDoc, collection, onSnapshot, deleteDoc, updateDoc } from "https://www.gstatic.com/firebasejs/11.6.1/firebase-firestore.js";

        const SESSION_KEY = 'fabriclens_session_v2';
        const CUSTOM_FB_KEY = 'fabriclens_custom_firebase_config';
        const DEMO_DB_KEY = 'fabriclens_demo_db';
        const appId = typeof __app_id !== 'undefined' ? __app_id : 'fabriclens-pro-v1';

        let firebaseConfig = { apiKey: "DEMO_MODE", projectId: "fabriclens-demo" };
        let isDemoMode = true;
        let db = null;
        let auth = null;

        let currentSession = null;
        let fabricsData = [];
        let membersData = [];
        let compressedBase64 = null;
        let extractedSignature = null;
        let lensTargetSignature = null;
        let lensUploadedSignature = null;
        let cameraStream = null;

        window.unsubFabrics = null;
        window.unsubMembers = null;

        lucide.createIcons();
        document.getElementById('fabric-date').valueAsDate = new Date();

        function loadSavedFirebaseConfig() {
            if (typeof __firebase_config !== 'undefined') {
                try {
                    const parsed = JSON.parse(__firebase_config);
                    if (parsed && parsed.apiKey && parsed.apiKey !== "DEMO_MODE") {
                        return parsed;
                    }
                } catch (e) {}
            }
            const stored = localStorage.getItem(CUSTOM_FB_KEY);
            if (stored) {
                try {
                    const parsed = JSON.parse(stored);
                    if (parsed && parsed.apiKey && parsed.projectId) {
                        return parsed;
                    }
                } catch (e) {}
            }
            return { apiKey: "DEMO_MODE", projectId: "fabriclens-demo" };
        }

        async function initFirebaseClient() {
            firebaseConfig = loadSavedFirebaseConfig();
            isDemoMode = !firebaseConfig.apiKey || firebaseConfig.apiKey === "DEMO_MODE";
            updateSyncModeUI();

            if (!isDemoMode) {
                try {
                    for (const existingApp of getApps()) {
                        await deleteApp(existingApp);
                    }
                    const app = initializeApp(firebaseConfig);
                    auth = getAuth(app);
                    db = getFirestore(app);
                    try {
                        await signInAnonymously(auth);
                    } catch (authErr) {
                        console.warn("Anonymous auth warning:", authErr);
                    }
                } catch (err) {
                    console.error("Firebase init failed:", err);
                    isDemoMode = true;
                    updateSyncModeUI();
                    showToast("Invalid Firebase config. Fell back to Local Demo Mode.", "error");
                }
            } else {
                db = null;
                auth = null;
            }
        }

        function updateSyncModeUI() {
            const banner = document.getElementById('mode-status-banner');
            const dot = document.getElementById('mode-dot');
            const text = document.getElementById('mode-text');
            const pill = document.getElementById('header-sync-pill');

            if (!isDemoMode) {
                banner.className = "mb-5 px-3.5 py-2.5 rounded-2xl border text-xs flex items-center justify-between gap-2 bg-emerald-500/10 border-emerald-500/30 text-emerald-200";
                dot.className = "w-2 h-2 rounded-full bg-emerald-400 animate-pulse";
                text.textContent = `Firestore Cloud Sync Active (${firebaseConfig.projectId})`;
                if (pill) {
                    pill.textContent = "CLOUD SYNC";
                    pill.className = "text-[10px] font-mono-code px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-300 border border-emerald-500/30";
                }
            } else {
                banner.className = "mb-5 px-3.5 py-2.5 rounded-2xl border text-xs flex items-center justify-between gap-2 bg-amber-500/10 border-amber-500/30 text-amber-200";
                dot.className = "w-2 h-2 rounded-full bg-amber-400";
                text.textContent = "Local Demo Mode (Same Browser Only)";
                if (pill) {
                    pill.textContent = "LOCAL DEMO";
                    pill.className = "text-[10px] font-mono-code px-2 py-0.5 rounded-full bg-amber-500/15 text-amber-300 border border-amber-500/30";
                }
            }
        }

        function computePatternSignatureFromCanvas(sourceCanvas) {
            const analysisCanvas = document.createElement('canvas');
            const W = 64, H = 64;
            analysisCanvas.width = W;
            analysisCanvas.height = H;
            const ctx = analysisCanvas.getContext('2d');
            ctx.drawImage(sourceCanvas, 0, 0, W, H);
            const data = ctx.getImageData(0, 0, W, H).data;

            const lum = new Float32Array(W * H);
            for (let y = 0; y < H; y++) {
                for (let x = 0; x < W; x++) {
                    const idx = (y * W + x) * 4;
                    lum[y * W + x] = 0.299 * data[idx] + 0.587 * data[idx + 1] + 0.114 * data[idx + 2];
                }
            }

            const gridColors = [];
            const cellW = W / 4;
            const cellH = H / 4;
            for (let gy = 0; gy < 4; gy++) {
                for (let gx = 0; gx < 4; gx++) {
                    let rSum = 0, gSum = 0, bSum = 0, n = 0;
                    const startX = Math.floor(gx * cellW);
                    const endX = Math.floor((gx + 1) * cellW);
                    const startY = Math.floor(gy * cellH);
                    const endY = Math.floor((gy + 1) * cellH);
                    for (let y = startY; y < endY; y++) {
                        for (let x = startX; x < endX; x++) {
                            const idx = (y * W + x) * 4;
                            rSum += data[idx];
                            gSum += data[idx + 1];
                            bSum += data[idx + 2];
                            n++;
                        }
                    }
                    gridColors.push(
                        Math.round(rSum / n),
                        Math.round(gSum / n),
                        Math.round(bSum / n)
                    );
                }
            }

            let horizDiff = 0, vertDiff = 0, highContrastCells = 0, totalPairs = 0;
            for (let y = 0; y < H - 1; y++) {
                for (let x = 0; x < W - 1; x++) {
                    const i = y * W + x;
                    const dx = Math.abs(lum[i + 1] - lum[i]);
                    const dy = Math.abs(lum[i + W] - lum[i]);
                    vertDiff += dx;
                    horizDiff += dy;
                    if (dx + dy > 36) highContrastCells++;
                    totalPairs++;
                }
            }

            const avgVertEdge = Math.min(100, Math.round((vertDiff / totalPairs) * 2.5));
            const avgHorizEdge = Math.min(100, Math.round((horizDiff / totalPairs) * 2.5));
            const patternDensity = Math.min(100, Math.round((highContrastCells / totalPairs) * 160));

            let patternType = "Solid Weave";
            if (patternDensity > 32 && Math.abs(avgVertEdge - avgHorizEdge) < 14) {
                patternType = "Checks / Print";
            } else if (avgVertEdge > avgHorizEdge + 10 && patternDensity > 14) {
                patternType = "Vertical Stripes";
            } else if (avgHorizEdge > avgVertEdge + 10 && patternDensity > 14) {
                patternType = "Horizontal Stripes";
            } else if (patternDensity > 18) {
                patternType = "Textured / Jacquard";
            }

            return {
                grid: gridColors,
                edges: [avgVertEdge, avgHorizEdge, patternDensity],
                patternType
            };
        }

        function computePatternMatchPercent(sigA, sigB) {
            if (!sigA || !sigB || !Array.isArray(sigA.grid) || !Array.isArray(sigB.grid)) return 0;
            let colorDiffSq = 0;
            const len = Math.min(sigA.grid.length, sigB.grid.length);
            for (let i = 0; i < len; i++) {
                const d = sigA.grid[i] - sigB.grid[i];
                colorDiffSq += d * d;
            }
            const rmsColorDiff = Math.sqrt(colorDiffSq / len);
            const colorSimilarity = Math.max(0, 1 - (rmsColorDiff / 160));

            const eA = sigA.edges || [0, 0, 0];
            const eB = sigB.edges || [0, 0, 0];
            const edgeDiff = (
                Math.abs(eA[0] - eB[0]) +
                Math.abs(eA[1] - eB[1]) +
                Math.abs(eA[2] - eB[2])
            ) / 3;
            const patternSimilarity = Math.max(0, 1 - (edgeDiff / 75));

            const combined = (colorSimilarity * 0.55) + (patternSimilarity * 0.45);
            return Math.max(1, Math.min(99, Math.round(combined * 100)));
        }

        window.addEventListener('DOMContentLoaded', async () => {
            await initFirebaseClient();
            const saved = localStorage.getItem(SESSION_KEY);
            if (saved) {
                try {
                    currentSession = JSON.parse(saved);
                    enterWorkspace(currentSession, true);
                } catch (e) {
                    localStorage.removeItem(SESSION_KEY);
                }
            }
        });

        window.openConfigModal = () => {
            const current = loadSavedFirebaseConfig();
            document.getElementById('firebase-config-input').value = current.apiKey === "DEMO_MODE"
                ? ""
                : JSON.stringify(current, null, 2);
            document.getElementById('config-modal').classList.remove('hidden');
            document.getElementById('config-modal').classList.add('flex');
        };

        window.closeConfigModal = () => {
            document.getElementById('config-modal').classList.add('hidden');
            document.getElementById('config-modal').classList.remove('flex');
        };

        window.saveFirebaseConfig = async () => {
            const raw = document.getElementById('firebase-config-input').value.trim();
            if (!raw) {
                showToast("Paste your Firebase config JSON first.", "error");
                return;
            }
            try {
                const parsed = JSON.parse(raw);
                if (!parsed.apiKey || !parsed.projectId) {
                    showToast("Config must include apiKey and projectId.", "error");
                    return;
                }
                localStorage.setItem(CUSTOM_FB_KEY, JSON.stringify(parsed));
                cleanupListeners();
                await initFirebaseClient();
                closeConfigModal();
                showToast("Connected to Firebase Firestore!", "success");
                if (currentSession) {
                    enterWorkspace(currentSession, false);
                }
            } catch (e) {
                showToast("Invalid JSON format. Check commas and quotes.", "error");
            }
        };

        window.resetFirebaseConfig = async () => {
            localStorage.removeItem(CUSTOM_FB_KEY);
            cleanupListeners();
            await initFirebaseClient();
            closeConfigModal();
            showToast("Switched to Local Demo Mode.", "info");
            if (currentSession) {
                enterWorkspace(currentSession, false);
            }
        };

        window.switchAuthTab = (tab) => {
            const isJoin = tab === 'join';
            document.getElementById('form-join').classList.toggle('hidden', !isJoin);
            document.getElementById('form-create').classList.toggle('hidden', isJoin);
            document.getElementById('tab-join').className = isJoin 
                ? 'py-2 text-xs font-semibold rounded-lg bg-slate-800 text-white shadow transition'
                : 'py-2 text-xs font-semibold rounded-lg text-slate-400 hover:text-white transition';
            document.getElementById('tab-create').className = !isJoin 
                ? 'py-2 text-xs font-semibold rounded-lg bg-slate-800 text-white shadow transition'
                : 'py-2 text-xs font-semibold rounded-lg text-slate-400 hover:text-white transition';
        };

        window.handleCreateGroup = async (e) => {
            e.preventDefault();
            const userName = document.getElementById('create-username').value.trim();
            const groupId = document.getElementById('create-groupid').value.trim().toLowerCase().replace(/\\s+/g, '-');
            const pin = document.getElementById('create-pin').value.trim();
            const userId = 'usr_' + Date.now() + '_' + Math.random().toString(36).slice(2, 6);

            if (!isDemoMode && db) {
                try {
                    const groupRef = doc(db, 'artifacts', appId, 'public', 'data', 'groups', groupId);
                    const snap = await getDoc(groupRef);
                    if (snap.exists()) {
                        showToast('Group ID already exists. Choose another name.', 'error');
                        return;
                    }
                    await setDoc(groupRef, { groupId, pin, createdAt: Date.now() });
                    await setDoc(doc(db, 'artifacts', appId, 'public', 'data', 'groups', groupId, 'members', userId), {
                        userId, userName, role: 'host', joinedAt: Date.now()
                    });
                } catch (err) {
                    console.error(err);
                    showToast('Firestore error creating group. Check Firestore rules.', 'error');
                    return;
                }
            } else {
                saveLocalDemoGroup(groupId, pin, { userId, userName, role: 'host', joinedAt: Date.now() });
            }

            const session = { groupId, pin, userId, userName, role: 'host' };
            localStorage.setItem(SESSION_KEY, JSON.stringify(session));
            enterWorkspace(session);
        };

        window.handleJoinGroup = async (e) => {
            e.preventDefault();
            const userName = document.getElementById('join-username').value.trim();
            const groupId = document.getElementById('join-groupid').value.trim().toLowerCase().replace(/\\s+/g, '-');
            const pin = document.getElementById('join-pin').value.trim();
            const userId = 'usr_' + Date.now() + '_' + Math.random().toString(36).slice(2, 6);

            if (!isDemoMode && db) {
                try {
                    const groupRef = doc(db, 'artifacts', appId, 'public', 'data', 'groups', groupId);
                    const snap = await getDoc(groupRef);
                    if (!snap.exists()) {
                        showToast(`Group "${groupId}" not found in Cloud.`, 'error');
                        return;
                    }
                    if (String(snap.data().pin).trim() !== pin) {
                        showToast('Incorrect Access PIN.', 'error');
                        return;
                    }
                    await setDoc(doc(db, 'artifacts', appId, 'public', 'data', 'groups', groupId, 'members', userId), {
                        userId, userName, role: 'member', joinedAt: Date.now()
                    });
                } catch (err) {
                    console.error(err);
                    showToast('Could not join group. Check network or Firestore rules.', 'error');
                    return;
                }
            } else {
                const demoStore = getLocalDemoStore();
                if (!demoStore[groupId] || String(demoStore[groupId].pin).trim() !== pin) {
                    showToast('Invalid Group Name or PIN in Local Demo Mode.', 'error');
                    return;
                }
                demoStore[groupId].members[userId] = { userId, userName, role: 'member', joinedAt: Date.now() };
                localStorage.setItem(DEMO_DB_KEY, JSON.stringify(demoStore));
            }

            const session = { groupId, pin, userId, userName, role: 'member' };
            localStorage.setItem(SESSION_KEY, JSON.stringify(session));
            enterWorkspace(session);
        };

        function enterWorkspace(session, isAutoLogin = false) {
            currentSession = session;
            cleanupListeners();
            updateSyncModeUI();

            document.getElementById('auth-screen').classList.add('hidden');
            document.getElementById('app-screen').classList.remove('hidden');
            document.getElementById('header-group-name').textContent = session.groupId;
            document.getElementById('header-group-pin').textContent = session.pin;
            document.getElementById('header-user-name').textContent = session.userName;
            updateRoleUI(session.role);

            if (isAutoLogin) showToast(`Welcome back, ${session.userName}`, 'info');

            if (!isDemoMode && db) {
                const membersCol = collection(db, 'artifacts', appId, 'public', 'data', 'groups', session.groupId, 'members');
                window.unsubMembers = onSnapshot(membersCol, (snapshot) => {
                    membersData = snapshot.docs.map(d => d.data());
                    const me = membersData.find(m => m.userId === currentSession.userId);
                    if (!me) {
                        showToast('Your access was revoked by a Host.', 'error');
                        handleSignOut(true);
                        return;
                    }
                    if (me.role !== currentSession.role) {
                        currentSession.role = me.role;
                        localStorage.setItem(SESSION_KEY, JSON.stringify(currentSession));
                        updateRoleUI(me.role);
                        showToast(`Role updated to ${me.role.toUpperCase()}`, 'info');
                    }
                    renderMembersList();
                }, (err) => {
                    console.error("Members snapshot error:", err);
                });

                const fabricsCol = collection(db, 'artifacts', appId, 'public', 'data', 'groups', session.groupId, 'fabrics');
                window.unsubFabrics = onSnapshot(fabricsCol, (snapshot) => {
                    fabricsData = snapshot.docs.map(d => ({ id: d.id, ...d.data() }))
                        .sort((a, b) => (b.createdAt || 0) - (a.createdAt || 0));
                    renderGallery();
                }, (err) => {
                    console.error("Fabrics snapshot error:", err);
                    showToast("Error syncing fabrics from Firestore.", "error");
                });
            } else {
                syncDemoState();
            }
        }

        function updateRoleUI(role) {
            const isHost = role === 'host';
            const badge = document.getElementById('header-role-badge');
            badge.textContent = role.toUpperCase();
            badge.className = isHost
                ? 'text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-cyan-500/15 text-cyan-300 border border-cyan-500/30'
                : 'text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-slate-800 text-slate-300 border border-slate-700';
            document.getElementById('btn-upload-trigger').classList.toggle('hidden', !isHost);
        }

        window.previewCompressedImage = (e) => {
            const file = e.target.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = (event) => {
                const img = new Image();
                img.onload = () => {
                    const canvas = document.createElement('canvas');
                    const MAX_DIM = 800;
                    let w = img.width, h = img.height;
                    if (w > h && w > MAX_DIM) { h *= MAX_DIM / w; w = MAX_DIM; }
                    else if (h > MAX_DIM) { w *= MAX_DIM / h; h = MAX_DIM; }

                    canvas.width = w;
                    canvas.height = h;
                    const ctx = canvas.getContext('2d');
                    ctx.drawImage(img, 0, 0, w, h);

                    extractedSignature = computePatternSignatureFromCanvas(canvas);
                    compressedBase64 = canvas.toDataURL('image/jpeg', 0.68);
                    const kb = Math.round((compressedBase64.length * 3) / 4 / 1024);

                    document.getElementById('upload-preview-img').src = compressedBase64;
                    document.getElementById('compression-badge').textContent = `${kb} KB • ${extractedSignature.patternType}`;
                    document.getElementById('upload-preview-box').classList.remove('hidden');
                };
                img.src = event.target.result;
            };
            reader.readAsDataURL(file);
        };

        window.handleUploadFabric = async (e) => {
            e.preventDefault();
            if (!compressedBase64) return;
            const name = document.getElementById('fabric-name').value.trim();
            const tagsInput = document.getElementById('fabric-tags').value.trim();
            const patternLabel = extractedSignature?.patternType || 'Standard Weave';
            const tags = tagsInput ? `${tagsInput}, ${patternLabel}` : patternLabel;
            const date = document.getElementById('fabric-date').value;
            const fabricId = 'fab_' + Date.now();

            const item = {
                id: fabricId,
                name,
                tags,
                date,
                image: compressedBase64,
                signature: extractedSignature,
                uploadedBy: currentSession.userName,
                createdAt: Date.now()
            };

            const btn = document.getElementById('btn-publish-fabric');
            btn.disabled = true;
            btn.textContent = "Publishing...";

            try {
                if (!isDemoMode && db) {
                    await setDoc(doc(db, 'artifacts', appId, 'public', 'data', 'groups', currentSession.groupId, 'fabrics', fabricId), item);
                } else {
                    const demoStore = getLocalDemoStore();
                    demoStore[currentSession.groupId].fabrics.unshift(item);
                    localStorage.setItem(DEMO_DB_KEY, JSON.stringify(demoStore));
                    syncDemoState();
                }
                closeUploadModal();
                showToast('Fabric & pattern published to catalog!', 'success');
            } catch (err) {
                console.error(err);
                showToast('Failed to publish fabric. Check Firestore permissions.', 'error');
            } finally {
                btn.disabled = false;
                btn.textContent = "Publish to Group Catalog";
            }
        };

        window.renderGallery = () => {
            const query = document.getElementById('search-input').value.toLowerCase();
            let list = [...fabricsData];

            if (query) {
                list = list.filter(f => 
                    (f.name && f.name.toLowerCase().includes(query)) || 
                    (f.tags && f.tags.toLowerCase().includes(query)) ||
                    (f.date && f.date.includes(query))
                );
            }

            if (lensTargetSignature) {
                list = list.map(f => {
                    const matchPct = computePatternMatchPercent(f.signature, lensTargetSignature);
                    return { ...f, matchPct };
                }).sort((a, b) => b.matchPct - a.matchPct);
            }

            document.getElementById('catalog-stats').textContent = `${list.length} Fabric${list.length === 1 ? '' : 's'}`;
            const grid = document.getElementById('fabric-grid');
            const empty = document.getElementById('empty-state');

            if (list.length === 0) {
                grid.innerHTML = '';
                empty.classList.remove('hidden');
                empty.classList.add('flex');
                return;
            }

            empty.classList.add('hidden');
            empty.classList.remove('flex');

            const isHost = currentSession?.role === 'host';
            grid.innerHTML = list.map(item => `
                <div class="fabric-card glass-panel rounded-2xl overflow-hidden flex flex-col">
                    <div class="relative aspect-square bg-slate-950 overflow-hidden">
                        <img src="${item.image}" alt="${item.name}" loading="lazy" class="w-full h-full object-cover">
                        ${item.matchPct !== undefined ? `
                            <span class="absolute top-2 left-2 px-2 py-0.5 rounded-md bg-cyan-500 text-slate-950 font-bold text-[10px] font-mono-code shadow">
                                ${item.matchPct}% MATCH
                            </span>` : ''}
                        ${isHost ? `
                            <button type="button" onclick="deleteFabric('${item.id}')" title="Delete Swatch" class="absolute top-2 right-2 p-1.5 rounded-lg bg-black/70 hover:bg-rose-600 text-white transition">
                                <i data-lucide="trash-2" class="w-3.5 h-3.5"></i>
                            </button>` : ''}
                    </div>
                    <div class="p-3.5 flex-1 flex flex-col justify-between">
                        <div>
                            <h3 class="font-bold text-xs sm:text-sm text-white truncate">${item.name}</h3>
                            <p class="text-[11px] text-cyan-400 mt-0.5 truncate">${item.tags || 'Standard Weave'}</p>
                        </div>
                        <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[10px] text-slate-400 font-mono-code">
                            <span>${item.date || ''}</span>
                            <span>${item.uploadedBy || ''}</span>
                        </div>
                    </div>
                </div>
            `).join('');
            lucide.createIcons();
        };

        window.deleteFabric = async (id) => {
            if (!isDemoMode && db) {
                await deleteDoc(doc(db, 'artifacts', appId, 'public', 'data', 'groups', currentSession.groupId, 'fabrics', id));
            } else {
                const demoStore = getLocalDemoStore();
                demoStore[currentSession.groupId].fabrics = demoStore[currentSession.groupId].fabrics.filter(f => f.id !== id);
                localStorage.setItem(DEMO_DB_KEY, JSON.stringify(demoStore));
                syncDemoState();
            }
            showToast('Fabric removed', 'info');
        };

        function renderMembersList() {
            document.getElementById('member-count-badge').textContent = membersData.length;
            const container = document.getElementById('members-list');
            const amIHost = currentSession.role === 'host';
            const hostCount = membersData.filter(m => m.role === 'host').length;

            container.innerHTML = membersData.map(m => {
                const isTargetHost = m.role === 'host';
                const isSelf = m.userId === currentSession.userId;
                const disableDemote = isTargetHost && hostCount <= 1;

                return `
                <div class="p-3 rounded-2xl bg-slate-900/90 border border-slate-800 flex items-center justify-between gap-2">
                    <div class="min-w-0">
                        <div class="flex items-center gap-1.5">
                            <span class="text-xs font-bold text-white truncate">${m.userName} ${isSelf ? '(You)' : ''}</span>
                        </div>
                        <span class="inline-block mt-1 text-[10px] font-mono-code uppercase px-2 py-0.5 rounded ${isTargetHost ? 'bg-cyan-500/15 text-cyan-300' : 'bg-slate-800 text-slate-400'}">
                            ${m.role}
                        </span>
                    </div>
                    ${amIHost ? `
                        <div class="flex items-center gap-1.5 shrink-0">
                            <button type="button" onclick="toggleMemberRole('${m.userId}', '${m.role}')" ${disableDemote ? 'disabled title="Sole host cannot be demoted"' : ''}
                                class="px-2.5 py-1.5 rounded-lg text-[11px] font-semibold border transition ${disableDemote ? 'opacity-40 cursor-not-allowed border-slate-700 text-slate-500' : isTargetHost ? 'border-amber-500/40 text-amber-300 hover:bg-amber-500/15' : 'border-cyan-500/40 text-cyan-300 hover:bg-cyan-500/15'}">
                                ${isTargetHost ? 'Demote' : 'Make Host'}
                            </button>
                            ${!isSelf ? `
                                <button type="button" onclick="removeMember('${m.userId}')" title="Revoke Access" class="p-1.5 rounded-lg bg-rose-500/15 hover:bg-rose-500/30 text-rose-400 transition">
                                    <i data-lucide="user-x" class="w-3.5 h-3.5"></i>
                                </button>` : ''}
                        </div>
                    ` : ''}
                </div>`;
            }).join('');
            lucide.createIcons();
        }

        window.toggleMemberRole = async (targetUserId, currentRole) => {
            const newRole = currentRole === 'host' ? 'member' : 'host';
            const hostCount = membersData.filter(m => m.role === 'host').length;
            if (currentRole === 'host' && hostCount <= 1) {
                showToast('Sole-host protection: Promote another host first.', 'error');
                return;
            }

            if (!isDemoMode && db) {
                await updateDoc(doc(db, 'artifacts', appId, 'public', 'data', 'groups', currentSession.groupId, 'members', targetUserId), { role: newRole });
            } else {
                const demoStore = getLocalDemoStore();
                demoStore[currentSession.groupId].members[targetUserId].role = newRole;
                localStorage.setItem(DEMO_DB_KEY, JSON.stringify(demoStore));
                syncDemoState();
            }
            showToast(`Updated role to ${newRole.toUpperCase()}`, 'success');
        };

        window.removeMember = async (targetUserId) => {
            if (!isDemoMode && db) {
                await deleteDoc(doc(db, 'artifacts', appId, 'public', 'data', 'groups', currentSession.groupId, 'members', targetUserId));
            } else {
                const demoStore = getLocalDemoStore();
                delete demoStore[currentSession.groupId].members[targetUserId];
                localStorage.setItem(DEMO_DB_KEY, JSON.stringify(demoStore));
                syncDemoState();
            }
            showToast('Member access revoked immediately.', 'info');
        };

        window.openLensModal = async () => {
            lensUploadedSignature = null;
            document.getElementById('lens-ref-file').value = '';
            document.getElementById('lens-modal').classList.remove('hidden');
            document.getElementById('lens-modal').classList.add('flex');
            try {
                cameraStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } });
                document.getElementById('lens-video').srcObject = cameraStream;
            } catch (err) {
                showToast('Camera unavailable; select a reference photo or scan.', 'info');
            }
        };

        window.closeLensModal = () => {
            if (cameraStream) {
                cameraStream.getTracks().forEach(t => t.stop());
                cameraStream = null;
            }
            document.getElementById('lens-modal').classList.add('hidden');
            document.getElementById('lens-modal').classList.remove('flex');
        };

        window.handleLensReferenceImage = (e) => {
            const file = e.target.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = (event) => {
                const img = new Image();
                img.onload = () => {
                    const c = document.createElement('canvas');
                    c.width = 128;
                    c.height = 128;
                    const ctx = c.getContext('2d');
                    ctx.drawImage(img, 0, 0, 128, 128);
                    lensUploadedSignature = computePatternSignatureFromCanvas(c);
                    showToast(`Reference loaded: ${lensUploadedSignature.patternType}`, 'info');
                };
                img.src = event.target.result;
            };
            reader.readAsDataURL(file);
        };

        window.captureAndMatchLens = () => {
            if (lensUploadedSignature) {
                lensTargetSignature = lensUploadedSignature;
            } else {
                const video = document.getElementById('lens-video');
                const canvas = document.createElement('canvas');
                canvas.width = 160;
                canvas.height = 160;
                const ctx = canvas.getContext('2d');
                if (video.srcObject) {
                    ctx.drawImage(video, 0, 0, 160, 160);
                    lensTargetSignature = computePatternSignatureFromCanvas(canvas);
                } else if (fabricsData.length > 0 && fabricsData[0].signature) {
                    lensTargetSignature = fabricsData[0].signature;
                } else {
                    lensTargetSignature = {
                        grid: Array(48).fill(120),
                        edges: [25, 25, 35],
                        patternType: "Checks / Print"
                    };
                }
            }

            closeLensModal();
            document.getElementById('lens-filter-label').textContent = `Pattern Match: ${lensTargetSignature.patternType}`;
            document.getElementById('lens-filter-pill').classList.remove('hidden');
            document.getElementById('lens-filter-pill').classList.add('flex');
            renderGallery();
            showToast(`Ranked by ${lensTargetSignature.patternType} & 4x4 grid similarity!`, 'success');
        };

        window.clearLensFilter = () => {
            lensTargetSignature = null;
            document.getElementById('lens-filter-pill').classList.add('hidden');
            document.getElementById('lens-filter-pill').classList.remove('flex');
            renderGallery();
        };

        window.openUploadModal = () => {
            compressedBase64 = null;
            extractedSignature = null;
            document.getElementById('fabric-file').value = '';
            document.getElementById('fabric-name').value = '';
            document.getElementById('fabric-tags').value = '';
            document.getElementById('upload-preview-box').classList.add('hidden');
            document.getElementById('upload-modal').classList.remove('hidden');
            document.getElementById('upload-modal').classList.add('flex');
        };
        window.closeUploadModal = () => {
            document.getElementById('upload-modal').classList.add('hidden');
            document.getElementById('upload-modal').classList.remove('flex');
        };
        window.toggleMembersDrawer = (open) => {
            const drawer = document.getElementById('members-drawer');
            drawer.classList.toggle('hidden', !open);
            drawer.classList.toggle('flex', open);
        };

        function cleanupListeners() {
            if (window.unsubFabrics) { window.unsubFabrics(); window.unsubFabrics = null; }
            if (window.unsubMembers) { window.unsubMembers(); window.unsubMembers = null; }
        }

        window.handleSignOut = (silent = false) => {
            cleanupListeners();
            localStorage.removeItem(SESSION_KEY);
            currentSession = null;
            fabricsData = [];
            membersData = [];
            toggleMembersDrawer(false);
            document.getElementById('app-screen').classList.add('hidden');
            document.getElementById('auth-screen').classList.remove('hidden');
            if (!silent) showToast('Signed out cleanly.', 'info');
        };

        function getLocalDemoStore() {
            return JSON.parse(localStorage.getItem(DEMO_DB_KEY) || '{}');
        }
        function saveLocalDemoGroup(groupId, pin, hostMember) {
            const store = getLocalDemoStore();
            store[groupId] = { pin, members: { [hostMember.userId]: hostMember }, fabrics: [] };
            localStorage.setItem(DEMO_DB_KEY, JSON.stringify(store));
        }
        function syncDemoState() {
            const store = getLocalDemoStore();
            const grp = store[currentSession.groupId];
            if (!grp || !grp.members[currentSession.userId]) {
                handleSignOut(true);
                return;
            }
            membersData = Object.values(grp.members);
            fabricsData = grp.fabrics || [];
            renderMembersList();
            renderGallery();
        }

        function showToast(msg, type = 'info') {
            const container = document.getElementById('toast-container');
            const colors = {
                success: 'border-emerald-500/40 bg-emerald-950/90 text-emerald-200',
                error: 'border-rose-500/40 bg-rose-950/90 text-rose-200',
                info: 'border-cyan-500/40 bg-slate-900/95 text-cyan-200'
            };
            const el = document.createElement('div');
            el.className = `px-4 py-2.5 rounded-xl border text-xs font-medium shadow-xl backdrop-blur-md transition-all ${colors[type]}`;
            el.textContent = msg;
            container.appendChild(el);
            setTimeout(() => { el.style.opacity = '0'; setTimeout(() => el.remove(), 300); }, 3200);
        }
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(code)

print("Generated fresh index.html")