<template>
  <div class="shell">
    <aside class="shell__side">
      <Sidebar />
    </aside>

    <div class="shell__body">
      <!-- 路由切换扫描条 -->
      <div class="scan" :class="{ 'scan--on': navigating }" aria-hidden="true" />

      <main class="shell__main">
        <router-view v-slot="{ Component }" :key="routerViewKey">
          <keep-alive :include="['QAChatView', 'UnifiedChatView']">
            <component :is="Component" />
          </keep-alive>
        </router-view>
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onErrorCaptured } from 'vue'
import { useRouter } from 'vue-router'
import Sidebar from './Sidebar.vue'

const router = useRouter()

const navigating = ref(false)
router.beforeEach(() => { navigating.value = true })
router.afterEach(() => { navigating.value = false })

// 错误边界：渲染崩溃时换 key 强制重挂 RouterView，避免页面永久卡死
const routerViewKey = ref(0)
let lastRecoveryAt = 0
onErrorCaptured((_err, _instance, _info) => {
  const now = Date.now()
  if (now - lastRecoveryAt > 500) {
    lastRecoveryAt = now
    routerViewKey.value++
  }
  return false
})
</script>

<style scoped>
.shell {
  display: flex;
  height: 100vh;
  height: 100dvh;
  background: var(--paper);
  overflow: hidden;
}

.shell__side {
  width: var(--sidebar-w);
  flex-shrink: 0;
  height: 100%;
  transition: width var(--dur-2) var(--ease-out);
}

.shell__body {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  position: relative;
}

/* ── 扫描条 ── */
.scan {
  height: 2px;
  width: 100%;
  overflow: hidden;
  flex-shrink: 0;
  background: transparent;
}
.scan--on { background: var(--accent-soft); }
.scan--on::after {
  content: '';
  display: block;
  height: 100%;
  width: 38%;
  background: var(--accent);
  animation: nav-scan .85s var(--ease-in-out) infinite;
}
@keyframes nav-scan {
  0%   { transform: translateX(-110%); }
  100% { transform: translateX(360%); }
}

.shell__main {
  flex: 1;
  min-height: 0;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
  overflow-x: hidden;
  background: var(--paper);
  scroll-behavior: smooth;
}

/* ── 响应式：窄屏侧栏收为图标栏 ── */
@media (max-width: 1000px) {
  .shell__side { width: 64px; }
  .shell__side :deep(.side__wordmark),
  .shell__side :deep(.side__group),
  .shell__side :deep(.nav__label),
  .shell__side :deep(.nav__dot),
  .shell__side :deep(.who__meta),
  .shell__side :deep(.who__out) { display: none; }
  .shell__side :deep(.side__brand) { justify-content: center; padding: 20px 0 16px; }
  .shell__side :deep(.side__nav) { padding: 12px 8px 18px; }
  .shell__side :deep(.nav) {
    justify-content: center;
    gap: 0;
    padding: 0;
    height: 42px;
    margin-bottom: 7px;
  }
  .shell__side :deep(.nav__icon) { font-size: 18px; }
  .shell__side :deep(.who) { justify-content: center; padding: 8px 0 10px; }
}

@media (max-width: 680px) {
  .shell { flex-direction: column; }
  .shell__side {
    width: 100%;
    height: auto;
    order: 2;
    border-top: 1px solid #26221B;
  }
  .shell__side :deep(.side__brand),
  .shell__side :deep(.side__foot) { display: none; }
  .shell__side :deep(.side) { flex-direction: row; }
  .shell__side :deep(.side__nav) {
    display: flex;
    flex-direction: row;
    justify-content: space-around;
    padding: 6px 4px;
    overflow-x: auto;
    width: 100%;
  }
  .shell__side :deep(.nav) { flex: 1; margin: 0 2px; padding: 8px 0; }
  .shell__side :deep(.nav--on::before) {
    left: 50%;
    top: auto;
    bottom: 0;
    width: 14px;
    height: 2px;
    transform: translateX(-50%);
  }
  .shell__body { order: 1; }
}
</style>
