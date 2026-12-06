<template>
  <div class="page-shell">
    <!-- ── 页头 ── -->
    <header class="dash-head">
      <p class="u-eyebrow anim-in">{{ today }} · {{ greeting }}</p>
      <h1 class="hero anim-up" style="--i: 1">
        {{ greetWord }}，<em>{{ auth.user?.username ?? '同学' }}</em>。
      </h1>
    </header>

    <!-- ── 入口矩阵 ── -->
    <div class="bento">
    <RouterLink to="/chat" class="pilot anim-up" style="--i: 3">
      <div class="pilot__glow" aria-hidden="true" />
      <div class="pilot__main">
        <span class="pilot__badge">
          <svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.7">
            <path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1" stroke-linecap="round" />
            <circle cx="12" cy="12" r="3.2" />
          </svg>
          AI 助手
        </span>
        <h2 class="pilot__title">直接说，剩下的交给它。</h2>
      </div>
      <span class="pilot__go">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7">
          <path d="M5 12h13M13 6.5 18.5 12 13 17.5" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
      </span>
    </RouterLink>
      <RouterLink
        v-for="(card, i) in featureCards"
        :key="card.route"
        :to="card.route"
        class="tile anim-up"
        :style="`--i: ${4 + i}`"
      >
        <div class="tile__top">
          <span class="tile__no">0{{ i + 1 }}</span>
          <span class="tile__icon">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor"
                 stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round">
              <path v-for="(d, k) in card.path" :key="k" :d="d" />
            </svg>
          </span>
        </div>

        <h3 class="tile__title">{{ card.title }}</h3>
        <span class="tile__foot">
          <span class="tile__action">{{ card.action }}</span>
          <svg class="tile__arrow" viewBox="0 0 24 24" width="14" height="14" fill="none"
               stroke="currentColor" stroke-width="1.8">
            <path d="M6 18 18 6M9.5 6H18v8.5" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </span>
      </RouterLink>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()

const now = new Date()
const h = now.getHours()
const greetWord = h < 6 ? '夜深了' : h < 11 ? '早上好' : h < 14 ? '中午好' : h < 18 ? '下午好' : '晚上好'
const greeting = h < 6 ? '深夜' : h < 11 ? '上午' : h < 14 ? '正午' : h < 18 ? '下午' : '晚间'
const today = computed(() =>
  now.toLocaleDateString('zh-CN', { month: 'long', day: 'numeric', weekday: 'long' })
)

const featureCards = [
  {
    title: '智能问答',
    action: '开始提问',
    route: '/qa',
    path: [
      'M4 5.5h16v10H9.5L5 19v-3.5H4z',
      'M8.5 9.5h7M8.5 12.5h4.5',
    ],
  },
  {
    title: '试卷批改',
    action: '提交试卷',
    route: '/exam',
    path: [
      'M6 3.5h8.5L19 8v12.5H6z',
      'M14 3.5V8h4.5',
      'M9 13.5l2 2 4-4.5',
    ],
  },
  {
    title: '简历审查',
    action: '上传简历',
    route: '/resume',
    path: [
      'M7 3.5h10a1.5 1.5 0 0 1 1.5 1.5v14a1.5 1.5 0 0 1-1.5 1.5H7A1.5 1.5 0 0 1 5.5 19V5A1.5 1.5 0 0 1 7 3.5z',
      'M12 8.2a2 2 0 1 1 0 4 2 2 0 0 1 0-4z',
      'M8.6 16.2c.5-1.7 1.9-2.6 3.4-2.6s2.9.9 3.4 2.6',
    ],
  },
  {
    title: '模拟面试',
    action: '开始面试',
    route: '/interview',
    path: [
      'M12 4.2a2.6 2.6 0 0 1 2.6 2.6v4.6a2.6 2.6 0 0 1-5.2 0V6.8A2.6 2.6 0 0 1 12 4.2z',
      'M7.4 11.2v.6a4.6 4.6 0 0 0 9.2 0v-.6',
      'M12 16.4V20M9.4 20h5.2',
    ],
  },
]
</script>

<style scoped>
/* ══ 页头 ══ */
.dash-head {
  padding-bottom: 20px;
  margin-bottom: 6px;
  border-bottom: 1px solid var(--line);
}

.hero {
  margin: 10px 0 8px;
  font-family: var(--font-serif);
  font-size: clamp(28px, 3.1vw, 40px);
  font-weight: 600;
  line-height: 1.24;
  letter-spacing: -.012em;
  color: var(--ink-1);
}
.hero em {
  font-style: normal;
  color: var(--accent);
}

/* ══ AI 助手 ══ */
.bento {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
  margin-top: 26px;
}

.pilot {
  position: relative;
  grid-column: span 2;
  grid-row: span 2;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: stretch;
  gap: 0;
  padding: 32px 34px;
  border-radius: var(--r-lg);
  background: var(--paper-deep);
  color: #FAF9F6;
  overflow: hidden;
  transition: transform var(--dur-2) var(--ease-out),
              box-shadow var(--dur-2) var(--ease-out);
}
.pilot::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(to right, rgba(255, 255, 255, .04) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(255, 255, 255, .04) 1px, transparent 1px);
  background-size: 44px 44px;
  mask-image: radial-gradient(70% 120% at 0% 0%, #000 20%, transparent 72%);
  pointer-events: none;
}
.pilot__glow {
  position: absolute;
  width: 380px;
  height: 380px;
  right: -110px;
  bottom: -190px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(217, 80, 43, .32), transparent 68%);
  pointer-events: none;
  transition: opacity var(--dur-3) var(--ease-out);
}
.pilot:hover {
  transform: translateY(-2px);
  box-shadow: 0 16px 40px -20px rgba(20, 19, 15, .55);
}
.pilot:hover .pilot__glow { opacity: .7; }

.pilot__main {
  position: relative;
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-width: 0;
}

.pilot__badge {
  align-self: flex-start;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px 4px 8px;
  border-radius: 100px;
  background: rgba(255, 255, 255, .08);
  border: 1px solid rgba(255, 255, 255, .1);
  font-size: 10.5px;
  letter-spacing: .1em;
  color: #C9C1AF;
  margin-bottom: 16px;
}
.pilot__title {
  margin: 0;
  max-width: 92%;
  font-family: var(--font-serif);
  font-size: clamp(21px, 2.1vw, 27px);
  font-weight: 600;
  line-height: 1.42;
  letter-spacing: -.005em;
  color: #FAF9F6;
}
.pilot__go {
  position: absolute;
  right: 30px;
  bottom: 28px;
  width: 46px;
  height: 46px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, .16);
  color: #FAF9F6;
  flex-shrink: 0;
  transition: background-color var(--dur-2) var(--ease-out),
              border-color var(--dur-2) var(--ease-out),
              transform var(--dur-2) var(--ease-out);
}
.pilot:hover .pilot__go {
  background: var(--accent);
  border-color: var(--accent);
  transform: translateX(3px) rotate(-45deg);
}

.tile {
  display: flex;
  flex-direction: column;
  min-height: 192px;
  padding: 20px 20px 17px;
  border: 1px solid var(--line);
  border-radius: var(--r-lg);
  background: var(--paper-raised);
  transition: border-color var(--dur-2) var(--ease-out),
              box-shadow var(--dur-2) var(--ease-out),
              transform var(--dur-2) var(--ease-out);
}
.tile:hover {
  border-color: var(--ink-1);
  transform: translateY(-3px);
  box-shadow: 0 14px 32px -22px rgba(20, 19, 15, .45);
}

.tile__top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 18px;
}
.tile__no {
  font-family: var(--font-serif);
  font-size: 11px;
  letter-spacing: .12em;
  color: var(--ink-4);
}
.tile__icon {
  width: 32px;
  height: 32px;
  display: grid;
  place-items: center;
  border-radius: 8px;
  background: var(--paper-sunk);
  color: var(--ink-2);
  transition: background-color var(--dur-2) var(--ease-out),
              color var(--dur-2) var(--ease-out);
}
.tile:hover .tile__icon {
  background: var(--accent-soft);
  color: var(--accent-deep);
}

.tile__title {
  margin: 0;
  font-family: var(--font-serif);
  font-size: 17px;
  font-weight: 600;
  letter-spacing: -.005em;
  color: var(--ink-1);
}
.tile__foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: auto;
  padding-top: 13px;
  border-top: 1px solid var(--line-soft);
}
.tile__action {
  font-size: 12px;
  font-weight: 550;
  letter-spacing: .02em;
  color: var(--ink-2);
  transition: color var(--dur-2) var(--ease-out);
}
.tile__arrow {
  color: var(--ink-4);
  transition: transform var(--dur-2) var(--ease-out),
              color var(--dur-2) var(--ease-out);
}
.tile:hover .tile__action { color: var(--accent-deep); }
.tile:hover .tile__arrow {
  color: var(--accent);
  transform: translate(2px, -2px);
}

/* ══ 响应式 ══ */
@media (max-width: 1180px) {
  .bento { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .pilot { grid-column: span 2; grid-row: span 1; min-height: 150px; }
  .pilot__title { max-width: 100%; }
  .tile { min-height: 132px; }
}
@media (max-width: 720px) {
  .bento { grid-template-columns: 1fr; }
  .pilot { grid-column: span 1; padding: 24px 22px; }
  .pilot__go { position: static; align-self: flex-end; margin-top: 18px; }
  .tile { min-height: 0; }
  .tile__top { margin-bottom: 20px; }
}
</style>
