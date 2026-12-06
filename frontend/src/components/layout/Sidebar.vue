<template>
  <div class="side">
    <!-- 品牌 -->
    <RouterLink to="/dashboard" class="side__brand">
      <span class="side__mark" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.6">
          <path d="M3 8.5 12 4l9 4.5-9 4.5-9-4.5Z" stroke-linejoin="round" />
          <path d="M6.5 10.6V16c0 1.4 2.5 2.6 5.5 2.6s5.5-1.2 5.5-2.6v-5.4" stroke-linecap="round" />
        </svg>
      </span>
      <span class="side__wordmark">
        <b>EduAgent</b>
        <i>AI 教学辅助</i>
      </span>
    </RouterLink>

    <nav class="side__nav" aria-label="主导航">
      <p class="side__group">学习</p>
      <RouterLink
        v-for="item in learnNav"
        :key="item.path"
        :to="item.path"
        class="nav"
        :class="{ 'nav--on': isActive(item.path) }"
      >
        <el-icon class="nav__icon"><component :is="item.icon" /></el-icon>
        <span class="nav__label">{{ item.label }}</span>
        <span class="nav__dot" aria-hidden="true" />
      </RouterLink>

      <template v-if="auth.isTeacher">
        <p class="side__group side__group--gap">管理</p>
        <RouterLink
          v-for="item in adminNav"
          :key="item.path"
          :to="item.path"
          class="nav"
          :class="{ 'nav--on': isActive(item.path) }"
          :title="item.label"
        >
          <el-icon class="nav__icon"><component :is="item.icon" /></el-icon>
          <span class="nav__label">{{ item.label }}</span>
          <span class="nav__dot" aria-hidden="true" />
        </RouterLink>
      </template>
    </nav>

    <!-- 底部：用户 -->
    <div class="side__foot">
      <div class="who">
        <span class="who__avatar">{{ initial }}</span>
        <span class="who__meta">
          <b>{{ auth.user?.username ?? '未登录' }}</b>
          <i>{{ roleLabel }}</i>
        </span>
        <button class="who__out" type="button" title="退出登录" @click="handleLogout">
          <el-icon><SwitchButton /></el-icon>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  House, ChatDotRound, Document, Postcard, Microphone,
  EditPen, Collection, SwitchButton, MagicStick,
} from '@element-plus/icons-vue'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

const learnNav = [
  { path: '/dashboard', label: '首页',      icon: House },
  { path: '/chat',      label: 'AI 助手',   icon: MagicStick },
  { path: '/qa',        label: '智能问答',  icon: ChatDotRound },
  { path: '/exam',      label: '试卷批改',  icon: Document },
  { path: '/resume',    label: '简历审查',  icon: Postcard },
  { path: '/interview', label: '模拟面试',  icon: Microphone },
]

const adminNav = [
  { path: '/teacher/exam-review',       label: '批改确认',    icon: EditPen },
  { path: '/teacher/knowledge-pending', label: '知识库待补充', icon: Collection },
]

function isActive(prefix: string) {
  return route.path === prefix || route.path.startsWith(prefix + '/')
}

const initial = computed(() => {
  const n = auth.user?.username ?? ''
  return n ? n.slice(0, 1).toUpperCase() : '?'
})

const roleLabel = computed(() => {
  const r = auth.user?.role
  return r === 'teacher' ? '教师' : r === 'admin' ? '管理员' : '学生'
})

function handleLogout() {
  auth.logout()
  router.push('/login')
}
</script>

<style scoped>
.side {
  height: 100%;
  display: flex;
  flex-direction: column;
  background: var(--paper-deep);
  color: #fff;
  border-right: 1px solid #26221B;
}

/* ── 品牌 ── */
.side__brand {
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 22px 20px 18px;
  border-bottom: 1px solid #26221B;
  flex-shrink: 0;
}
.side__mark {
  width: 30px;
  height: 30px;
  display: grid;
  place-items: center;
  border-radius: 7px;
  background: var(--accent);
  color: #fff;
  flex-shrink: 0;
  box-shadow: 0 2px 10px rgba(217, 80, 43, .38);
}
.side__wordmark {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
  min-width: 0;
}
.side__wordmark b {
  font-family: var(--font-serif);
  font-size: 15.5px;
  font-weight: 600;
  letter-spacing: .01em;
  color: #F5F3ED;
}
.side__wordmark i {
  font-style: normal;
  font-size: 10.5px;
  letter-spacing: .18em;
  color: #6E6656;
  margin-top: 3px;
}

/* ── 导航 ── */
.side__nav {
  flex: 1;
  overflow-y: auto;
  padding: 14px 10px 20px;
}
.side__group {
  margin: 6px 10px 8px;
  font-size: 9.5px;
  font-weight: 600;
  letter-spacing: .2em;
  text-transform: uppercase;
  color: #57503F;
}
.side__group--gap { margin-top: 22px; }

.nav {
  position: relative;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 9px 11px;
  margin-bottom: 2px;
  border-radius: 6px;
  color: #A39B89;
  font-size: 13.5px;
  font-weight: 500;
  transition: color var(--dur-1) var(--ease-out),
              background-color var(--dur-1) var(--ease-out);
}
.nav::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  width: 2px;
  height: 0;
  border-radius: 2px;
  background: var(--accent);
  transform: translateY(-50%);
  transition: height var(--dur-2) var(--ease-spring);
}
.nav:hover {
  color: #E8E4DA;
  background: rgba(255, 255, 255, .045);
}
.nav--on {
  color: #FAF9F6;
  background: rgba(255, 255, 255, .07);
}
.nav--on::before { height: 15px; }

.nav__icon {
  font-size: 15px;
  opacity: .62;
  transition: opacity var(--dur-1) var(--ease-out);
}
.nav--on .nav__icon,
.nav:hover .nav__icon { opacity: 1; }

.nav__label { flex: 1; min-width: 0; }

.nav__dot {
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: var(--accent);
  opacity: 0;
  transform: scale(.4);
  transition: opacity var(--dur-2) var(--ease-out),
              transform var(--dur-2) var(--ease-spring);
}
.nav--on .nav__dot {
  opacity: 1;
  transform: scale(1);
}

/* ── 用户 ── */
.side__foot {
  border-top: 1px solid #26221B;
  padding: 12px 12px 14px;
  flex-shrink: 0;
}
.who {
  display: flex;
  align-items: center;
  gap: 9px;
  padding: 5px 6px;
  border-radius: 7px;
  transition: background-color var(--dur-1) var(--ease-out);
}
.who:hover { background: rgba(255, 255, 255, .04); }

.who__avatar {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  background: #2A2620;
  color: #C9C2B2;
  font-size: 12px;
  font-weight: 600;
  font-family: var(--font-serif);
  flex-shrink: 0;
}
.who__meta {
  display: flex;
  flex-direction: column;
  line-height: 1.25;
  min-width: 0;
  flex: 1;
}
.who__meta b {
  font-size: 12.5px;
  font-weight: 550;
  color: #E8E4DA;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.who__meta i {
  font-style: normal;
  font-size: 10.5px;
  color: #6E6656;
  margin-top: 2px;
}
.who__out {
  width: 26px;
  height: 26px;
  display: grid;
  place-items: center;
  border: 0;
  border-radius: 5px;
  background: transparent;
  color: #6E6656;
  cursor: pointer;
  flex-shrink: 0;
  transition: color var(--dur-1) var(--ease-out),
              background-color var(--dur-1) var(--ease-out);
}
.who__out:hover {
  color: var(--accent);
  background: rgba(217, 80, 43, .1);
}
</style>
