<template>
  <div class="app">
    <header class="header">
      <h1>🧧 祝福语生成器</h1>
      <p class="subtitle">输入信息，AI生成个性化祝福</p>
    </header>

    <main class="main">
      <!-- 输入表单 -->
      <section class="form-section" v-if="!results.length">
        <div class="form-group">
          <label>称呼 *</label>
          <input 
            v-model="form.name" 
            placeholder="如：妈妈、领导、闺蜜"
            class="input"
          />
        </div>

        <div class="form-group">
          <label>辈分</label>
          <div class="radio-group">
            <label v-for="option in seniorityOptions" :key="option.value">
              <input 
                type="radio" 
                v-model="form.seniority" 
                :value="option.value"
              />
              {{ option.label }}
            </label>
          </div>
        </div>

        <div class="form-group">
          <label>近况（可选）</label>
          <div class="tags">
            <span 
              v-for="tag in situationTags" 
              :key="tag"
              :class="['tag', { active: form.situation === tag }]"
              @click="form.situation = form.situation === tag ? '' : tag"
            >
              {{ tag }}
            </span>
          </div>
        </div>

        <div class="form-group">
          <label>场合</label>
          <div class="radio-group">
            <label v-for="option in occasionOptions" :key="option.value">
              <input 
                type="radio" 
                v-model="form.occasion" 
                :value="option.value"
              />
              {{ option.label }}
            </label>
          </div>
        </div>

        <div class="form-group">
          <label>风格</label>
          <div class="radio-group">
            <label v-for="option in styleOptions" :key="option.value">
              <input 
                type="radio" 
                v-model="form.style" 
                :value="option.value"
              />
              {{ option.label }}
            </label>
          </div>
        </div>

        <div class="form-group">
          <label>节日 *</label>
          <div class="festival-grid">
            <button 
              v-for="festival in festivals" 
              :key="festival.value"
              :class="['festival-btn', { active: form.festival === festival.value }]"
              @click="form.festival = festival.value"
            >
              {{ festival.emoji }} {{ festival.label }}
            </button>
          </div>
        </div>

        <div class="form-group checkbox">
          <label>
            <input type="checkbox" v-model="form.useZodiac" />
            融入生肖元素
          </label>
        </div>

        <button 
          class="generate-btn" 
          @click="generate"
          :disabled="!canGenerate || loading"
        >
          {{ loading ? '生成中...' : '生成祝福语' }}
        </button>
      </section>

      <!-- 生成结果 -->
      <section class="results-section" v-else>
        <h2>📝 生成结果</h2>
        
        <div class="results-list">
          <div 
            v-for="(result, index) in results" 
            :key="index"
            class="result-card"
          >
            <div class="result-header">
              <span class="result-number">版本 {{ index + 1 }}</span>
              <button class="copy-btn" @click="copy(result)">
                {{ copiedIndex === index ? '✓ 已复制' : '📋 复制' }}
              </button>
            </div>
            <div class="result-content">{{ result }}</div>
          </div>
        </div>

        <div class="actions">
          <button class="secondary-btn" @click="results = []">
            ← 重新生成
          </button>
        </div>
      </section>
    </main>

    <footer class="footer">
      <p>Made with ❤️ by Kimi Claw</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

// 表单数据
const form = ref({
  name: '',
  seniority: 'peer',
  situation: '',
  occasion: 'warm',
  style: 'normal',
  festival: 'spring',
  useZodiac: true
})

// 选项配置
const seniorityOptions = [
  { value: 'elder', label: '长辈' },
  { value: 'peer', label: '平辈' },
  { value: 'junior', label: '晚辈' }
]

const situationTags = ['升职', '搬家', '新婚', '毕业', '康复', '退休', '生日', '生子']

const occasionOptions = [
  { value: 'formal', label: '正式' },
  { value: 'warm', label: '温馨' },
  { value: 'humor', label: '幽默' }
]

const styleOptions = [
  { value: 'literary', label: '文艺' },
  { value: 'normal', label: '正常' },
  { value: 'funny', label: '土味' }
]

const festivals = [
  { value: 'spring', label: '春节', emoji: '🧧' },
  { value: 'lantern', label: '元宵', emoji: '🏮' },
  { value: 'qingming', label: '清明', emoji: '🌿' },
  { value: 'labor', label: '劳动节', emoji: '👷' },
  { value: 'youth', label: '青年节', emoji: '🔥' },
  { value: 'children', label: '儿童节', emoji: '🎈' },
  { value: 'dragon', label: '端午', emoji: '🐲' },
  { value: 'qixi', label: '七夕', emoji: '💕' },
  { value: 'midautumn', label: '中秋', emoji: '🥮' },
  { value: 'teacher', label: '教师节', emoji: '👨‍🏫' },
  { value: 'national', label: '国庆', emoji: '🇨🇳' },
  { value: 'double11', label: '光棍节', emoji: '👀' },
  { value: 'christmas', label: '圣诞', emoji: '🎄' },
  { value: 'newyear', label: '元旦', emoji: '🎆' }
]

// 状态
const loading = ref(false)
const results = ref([])
const copiedIndex = ref(-1)

// 计算属性
const canGenerate = computed(() => {
  return form.value.name && form.value.festival
})

// 生成祝福语
async function generate() {
  loading.value = true
  
  try {
    const festivalLabel = festivals.find(f => f.value === form.value.festival)?.label
    const prompt = `请生成3条${festivalLabel}祝福语：

接收人：${form.value.name}（${seniorityOptions.find(s => s.value === form.value.seniority)?.label}）
${form.value.situation ? `近况：${form.value.situation}` : ''}
场合：${occasionOptions.find(o => o.value === form.value.occasion)?.label}
风格：${styleOptions.find(s => s.value === form.value.style)?.label}
${form.value.useZodiac ? '融入生肖蛇年元素' : ''}

要求：
1. 每条30-80字
2. 符合中文祝福语境
3. 三条风格略有不同
4. 适当使用emoji

请直接输出3条祝福语，用数字1、2、3标记。`

    // 调用 Pollinations.ai（免费，无需key）
    const response = await fetch('https://text.pollinations.ai/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        messages: [{ role: 'user', content: prompt }],
        seed: Math.floor(Math.random() * 1000)
      })
    })
    
    const text = await response.text()
    
    // 解析结果
    const blessings = text.split(/\d+\./).filter(s => s.trim()).map(s => s.trim())
    results.value = blessings.slice(0, 3)
    
  } catch (error) {
    alert('生成失败，请重试')
    console.error(error)
  } finally {
    loading.value = false
  }
}

// 复制功能
async function copy(text) {
  try {
    await navigator.clipboard.writeText(text)
    copiedIndex.value = results.value.indexOf(text)
    setTimeout(() => copiedIndex.value = -1, 2000)
  } catch (err) {
    console.error('复制失败', err)
  }
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.app {
  min-height: 100vh;
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 50%, #c44569 100%);
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  display: flex;
  flex-direction: column;
}

.header {
  text-align: center;
  padding: 40px 20px;
  color: white;
}

.header h1 {
  font-size: 2.5rem;
  margin-bottom: 10px;
}

.subtitle {
  opacity: 0.9;
  font-size: 1.1rem;
}

.main {
  flex: 1;
  max-width: 600px;
  width: 100%;
  margin: 0 auto;
  padding: 0 20px 40px;
}

.form-section, .results-section {
  background: white;
  border-radius: 20px;
  padding: 30px;
  box-shadow: 0 10px 40px rgba(0,0,0,0.2);
}

.form-group {
  margin-bottom: 24px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: 600;
  color: #333;
}

.input {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 10px;
  font-size: 16px;
  transition: border-color 0.3s;
}

.input:focus {
  outline: none;
  border-color: #ee5a6f;
}

.radio-group {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}

.radio-group label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-weight: normal;
  cursor: pointer;
  padding: 8px 16px;
  border-radius: 20px;
  background: #f5f5f5;
  transition: all 0.3s;
}

.radio-group label:has(input:checked) {
  background: #ee5a6f;
  color: white;
}

.radio-group input {
  display: none;
}

.tags {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.tag {
  padding: 8px 16px;
  border-radius: 20px;
  background: #f5f5f5;
  cursor: pointer;
  transition: all 0.3s;
}

.tag.active {
  background: #ee5a6f;
  color: white;
}

.festival-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}

.festival-btn {
  padding: 12px 8px;
  border: 2px solid #e0e0e0;
  border-radius: 10px;
  background: white;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.3s;
}

.festival-btn.active {
  border-color: #ee5a6f;
  background: #ee5a6f;
  color: white;
}

.checkbox label {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.checkbox input {
  width: 20px;
  height: 20px;
}

.generate-btn {
  width: 100%;
  padding: 16px;
  border: none;
  border-radius: 12px;
  background: linear-gradient(135deg, #ee5a6f, #c44569);
  color: white;
  font-size: 18px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.3s, box-shadow 0.3s;
}

.generate-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 5px 20px rgba(238, 90, 111, 0.4);
}

.generate-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.results-section h2 {
  text-align: center;
  margin-bottom: 24px;
  color: #333;
}

.results-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-bottom: 24px;
}

.result-card {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 20px;
  border-left: 4px solid #ee5a6f;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.result-number {
  font-weight: 600;
  color: #ee5a6f;
}

.copy-btn {
  padding: 6px 12px;
  border: 1px solid #ddd;
  border-radius: 6px;
  background: white;
  cursor: pointer;
  font-size: 14px;
}

.copy-btn:hover {
  background: #f5f5f5;
}

.result-content {
  line-height: 1.6;
  color: #333;
  white-space: pre-wrap;
}

.actions {
  display: flex;
  justify-content: center;
}

.secondary-btn {
  padding: 12px 24px;
  border: 2px solid #ee5a6f;
  border-radius: 8px;
  background: white;
  color: #ee5a6f;
  cursor: pointer;
  font-size: 16px;
}

.secondary-btn:hover {
  background: #ee5a6f;
  color: white;
}

.footer {
  text-align: center;
  padding: 20px;
  color: white;
  opacity: 0.8;
}

@media (max-width: 480px) {
  .festival-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .header h1 {
    font-size: 2rem;
  }
}
</style>
