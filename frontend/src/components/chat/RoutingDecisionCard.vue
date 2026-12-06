<template>
  <div class="routing-card">
    <div class="routing-header">
      <el-icon class="routing-icon"><Connection /></el-icon>
      <span class="routing-title">路由决策</span>
      <span class="confidence-value">{{ Math.round(confidence * 100) }}% 置信度</span>
    </div>
    <div class="routing-body">
      <div class="routing-agent">
        <span class="label">识别意图</span>
        <span class="agent-value">{{ agentDisplay }}</span>
      </div>
      <div class="routing-reason">
        <span class="label">判断依据</span>
        <span class="reason-text">{{ reason }}</span>
      </div>
      <div class="routing-mode">
        <span class="label">执行模式</span>
        <span class="mode-text">{{ modeDisplay }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { Connection } from '@element-plus/icons-vue'

const props = defineProps<{
  agentType: string
  agentDisplay: string
  confidence: number
  reason: string
  executionMode: string
}>()

const modeDisplay = computed(() => {
  const map: Record<string, string> = {
    single:   '单 Agent 直达',
    pipeline: '多 Agent 协同',
    clarify:  '需要澄清',
  }
  return map[props.executionMode] ?? props.executionMode
})
</script>

<style scoped>
.routing-card {
  background: var(--paper-raised);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 10px 14px;
  margin-bottom: 4px;
  font-size: 13px;
}
.routing-header {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 8px;
  font-weight: 550;
  color: var(--ink-2);
}
.routing-icon {
  font-size: 14px;
}
.routing-title {
  flex: 1;
}
.confidence-value {
  font-size: 11px;
  letter-spacing: .04em;
  color: var(--ink-4);
}
.agent-value {
  font-size: 12.5px;
  font-weight: 550;
  color: var(--ink-1);
}

.routing-body {
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.routing-agent,
.routing-reason,
.routing-mode {
  display: flex;
  align-items: flex-start;
  gap: 8px;
}
.label {
  color: var(--ink-3);
  min-width: 52px;
  flex-shrink: 0;
}
.reason-text,
.mode-text {
  color: var(--ink-2);
  line-height: 1.5;
}
</style>
