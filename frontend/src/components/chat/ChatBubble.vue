<template>
  <div class="chat-bubble" :class="role">
    <div class="avatar">
      <span v-if="role === 'assistant'" class="avatar-ai">AI</span>
      <span v-else class="avatar-me">我</span>
    </div>
    <div class="bubble-body">
      <div class="bubble-content">
        <slot />
      </div>
      <div v-if="role === 'assistant' && sources?.length" class="sources">
        <el-collapse>
          <el-collapse-item title="参考来源" name="sources">
            <ul>
              <li v-for="(src, i) in sources" :key="i">{{ src }}</li>
            </ul>
          </el-collapse-item>
        </el-collapse>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  role: 'user' | 'assistant'
  sources?: string[]
}>()
</script>

<style scoped>
.chat-bubble {
  display: flex;
  gap: 10px;
  margin-bottom: 16px;
}
.chat-bubble.user {
  flex-direction: row-reverse;
}
.avatar {
  flex-shrink: 0;
  width: 28px;
  height: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 2px;
}
.avatar span {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10.5px;
  font-weight: 600;
  letter-spacing: .02em;
}
.avatar-ai {
  background: var(--paper-deep);
  color: #FAF9F6;
}
.avatar-me {
  background: var(--accent-soft);
  color: var(--accent-deep);
}
.bubble-body {
  max-width: 72%;
}
.bubble-content {
  padding: 11px 15px;
  border-radius: var(--r-md);
  font-size: 13.5px;
  line-height: 1.72;
  letter-spacing: .01em;
  word-break: break-word;
}
.user .bubble-content {
  background: var(--accent);
  color: #fff;
  border-bottom-right-radius: 4px;
}
.assistant .bubble-content {
  background: var(--paper-raised);
  border: 1px solid var(--line);
  border-bottom-left-radius: 4px;
}
.sources {
  margin-top: 6px;
  font-size: 12px;
}
.sources ul {
  margin: 0;
  padding-left: 16px;
  color: var(--ink-3);
}
</style>
