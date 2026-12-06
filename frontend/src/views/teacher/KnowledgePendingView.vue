<template>
  <div class="knowledge-pending">
    <header class="biz-head">
      <p class="u-eyebrow">Knowledge Base</p>
      <h1 class="biz-title">知识库待补充</h1>
      <p class="biz-sub">RAG 未覆盖的问题会进入队列，由教师补充标准答案后回流到知识库。</p>
    </header>

    <section class="panel">
      <header class="panel__head">
        <h2 class="panel__title">待补充问题</h2>
        <span class="panel__note">接口未接入</span>
      </header>
      <div class="panel__body">
        <p class="empty-line">
          数据表 <code>knowledge_pending_queue</code> 已就绪，后端尚未提供读取接口，此处暂不做展示。
        </p>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.panel {
  background: var(--paper-raised);
  border: 1px solid var(--line);
  border-radius: var(--r-lg);
  overflow: hidden;
}
.panel__head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 22px;
  border-bottom: 1px solid var(--line);
}
.panel__title {
  font-family: var(--font-serif);
  font-size: 15px;
  font-weight: 600;
  letter-spacing: .01em;
  margin: 0;
}
.panel__note {
  font-size: 11px;
  color: var(--ink-4);
  letter-spacing: .08em;
  text-transform: uppercase;
}
.panel__body {
  padding: 28px 22px 34px;
}
.empty-line code {
  font-family: var(--font-mono);
  font-size: 11.5px;
  color: var(--ink-2);
  background: var(--paper-sunk);
  padding: 1px 5px;
  border-radius: 3px;
}
</style>
