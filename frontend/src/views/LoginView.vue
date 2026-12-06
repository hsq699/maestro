<template>
  <div class="auth">
    <!-- ── 左：品牌 ── -->
    <section class="auth__brand">
      <div class="brand__grid" aria-hidden="true" />

      <header class="brand__top anim-up" style="--i: 0">
        <span class="brand__mark">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6">
            <path d="M3 8.5 12 4l9 4.5-9 4.5-9-4.5Z" stroke-linejoin="round" />
            <path d="M6.5 10.6V16c0 1.4 2.5 2.6 5.5 2.6s5.5-1.2 5.5-2.6v-5.4" stroke-linecap="round" />
          </svg>
        </span>
        <span class="brand__name">EduAgent</span>
        <span class="brand__tag">AI 教学辅助</span>
      </header>

      <div class="brand__body">
        <h1 class="brand__title">
          <span class="anim-up" style="--i: 1">把知识</span>
          <span class="anim-up" style="--i: 2"><em>拆开</em>，</span>
          <span class="anim-up" style="--i: 3">再讲清楚。</span>
        </h1>
        <ul class="brand__points anim-up" style="--i: 5">
          <li><b>01</b> 简历六维诊断</li>
          <li><b>02</b> 试卷批改与得分点</li>
          <li><b>03</b> 模拟面试双轨考察</li>
        </ul>
      </div>

      <footer class="brand__foot anim-in" style="--i: 6">
        <span>v1.0 · 本地部署</span>
        <span>黑马程序员 · 大模型学科</span>
      </footer>
    </section>

    <!-- ── 右：表单 ── -->
    <section class="auth__panel">
      <div class="panel">
        <p class="panel__eyebrow anim-in" style="--i: 1">Sign in</p>
        <h2 class="panel__title anim-up" style="--i: 2">欢迎回来</h2>
        <el-form
          ref="formRef"
          class="panel__form anim-up"
          style="--i: 4"
          :model="form"
          :rules="rules"
          label-position="top"
          @submit.prevent="handleLogin"
        >
          <el-form-item label="用户名" prop="username">
            <el-input
              v-model="form.username"
              size="large"
              autocomplete="username"
            />
          </el-form-item>

          <el-form-item label="密码" prop="password">
            <el-input
              v-model="form.password"
              type="password"
              size="large"
              autocomplete="current-password"
              show-password
              @keyup.enter="handleLogin"
            />
          </el-form-item>

          <el-button
            class="panel__submit"
            type="primary"
            size="large"
            :loading="loading"
            @click="handleLogin"
          >
            {{ loading ? '正在验证' : '登录' }}
          </el-button>
        </el-form>

        <p class="panel__hint anim-in" style="--i: 5">
          账号由管理员开通，忘记密码联系教师。
        </p>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'
import { authApi } from '@/api/auth'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const auth = useAuthStore()

const formRef = ref<FormInstance>()
const loading = ref(false)
const form = reactive({ username: '', password: '' })

const rules: FormRules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }],
}

async function handleLogin() {
  await formRef.value?.validate()
  loading.value = true
  try {
    const { data } = await authApi.login({
      username: form.username,
      password: form.password,
    })
    auth.login(data.access_token, {
      userId: data.user_id,
      role: data.role as 'student' | 'teacher' | 'admin',
      tenantId: '',
      username: form.username,
    })
    router.push('/dashboard')
  } catch {
    ElMessage.error('用户名或密码错误')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth {
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  min-height: 100vh;
  min-height: 100dvh;
  background: var(--paper);
}

/* ══ 左：品牌 ══ */
.auth__brand {
  position: relative;
  display: flex;
  flex-direction: column;
  padding: 40px 56px 32px;
  background: var(--paper-deep);
  color: #FAF9F6;
  overflow: hidden;
}

/* 极细网格 */
.brand__grid {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(to right, rgba(255, 255, 255, .045) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(255, 255, 255, .045) 1px, transparent 1px);
  background-size: 72px 72px;
  mask-image: radial-gradient(120% 90% at 20% 10%, #000 30%, transparent 78%);
  pointer-events: none;
}
/* 朱砂光斑 */
.auth__brand::after {
  content: '';
  position: absolute;
  width: 520px;
  height: 520px;
  right: -190px;
  bottom: -220px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(217, 80, 43, .22), transparent 68%);
  filter: blur(6px);
  pointer-events: none;
}

.brand__top {
  position: relative;
  display: flex;
  align-items: center;
  gap: 10px;
}
.brand__mark {
  width: 30px;
  height: 30px;
  display: grid;
  place-items: center;
  border-radius: 7px;
  background: var(--accent);
  color: #fff;
  box-shadow: 0 2px 14px rgba(217, 80, 43, .45);
}
.brand__name {
  font-family: var(--font-serif);
  font-size: 15px;
  font-weight: 600;
  letter-spacing: .01em;
}
.brand__tag {
  margin-left: 4px;
  padding-left: 12px;
  border-left: 1px solid rgba(255, 255, 255, .16);
  font-size: 10.5px;
  letter-spacing: .18em;
  color: #7C7462;
}

.brand__body {
  position: relative;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  max-width: 560px;
}

.brand__title {
  margin: 0 0 22px;
  font-family: var(--font-serif);
  font-size: clamp(38px, 4.4vw, 62px);
  font-weight: 600;
  line-height: 1.16;
  letter-spacing: -.01em;
  color: #FAF9F6;
}
.brand__title span { display: block; }
.brand__title em {
  font-style: normal;
  color: var(--accent);
  position: relative;
}
.brand__title em::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: .08em;
  height: .34em;
  background: rgba(217, 80, 43, .2);
  z-index: -1;
}

.brand__points {
  display: flex;
  gap: 30px;
  margin: 0;
  padding: 0;
  list-style: none;
  flex-wrap: wrap;
}
.brand__points li {
  font-size: 12.5px;
  color: #857D6B;
  letter-spacing: .01em;
}
.brand__points b {
  display: block;
  font-family: var(--font-serif);
  font-size: 11px;
  font-weight: 500;
  color: var(--accent);
  margin-bottom: 5px;
  letter-spacing: .1em;
}

.brand__foot {
  position: relative;
  display: flex;
  justify-content: space-between;
  gap: 16px;
  padding-top: 18px;
  border-top: 1px solid rgba(255, 255, 255, .09);
  font-size: 10.5px;
  letter-spacing: .1em;
  color: #5E5747;
}

/* ══ 右：表单 ══ */
.auth__panel {
  display: grid;
  place-items: center;
  padding: 48px 32px;
  background: var(--paper);
}
.panel {
  width: 100%;
  max-width: 352px;
}
.panel__eyebrow {
  margin: 0 0 14px;
  font-size: 10px;
  font-weight: 600;
  letter-spacing: .26em;
  text-transform: uppercase;
  color: var(--ink-4);
}
.panel__title {
  margin: 0 0 30px;
  font-family: var(--font-serif);
  font-size: 30px;
  font-weight: 600;
  letter-spacing: -.01em;
  color: var(--ink-1);
}
.panel__form :deep(.el-form-item) { margin-bottom: 18px; }
.panel__submit {
  width: 100%;
  margin-top: 6px;
  letter-spacing: .04em;
}
.panel__hint {
  margin: 22px 0 0;
  font-size: 11.5px;
  line-height: 1.7;
  color: var(--ink-4);
}

/* ══ 响应式 ══ */
@media (max-width: 940px) {
  .auth { grid-template-columns: 1fr; }
  .auth__brand {
    padding: 26px 26px 30px;
    min-height: 220px;
  }
  .brand__title { font-size: 32px; margin-bottom: 16px; }
  .brand__points, .brand__foot { display: none; }
  .auth__panel { padding: 38px 24px 56px; }
}

@media (max-width: 520px) {
  .brand__title { font-size: 27px; }
  .brand__tag { display: none; }
}
</style>
