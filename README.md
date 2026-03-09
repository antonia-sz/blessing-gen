# BlessingGen / 祝福语生成器

🧧 根据称呼、辈分、场合、风格、节日等信息，AI生成个性化祝福语

## 功能特点

- ✨ 支持14个节日：春节、元宵、清明、劳动节、青年节、儿童节、端午、七夕、中秋、教师节、国庆、光棍节、圣诞、元旦
- 👨‍👩‍👧‍👦 三种辈分：长辈、平辈、晚辈
- 🎨 多种风格：正式、温馨、幽默
- 📝 三种文案风格：文艺、正常、土味
- 🏷️ 可选近况标签：升职、搬家、新婚、毕业、康复、退休、生日、生子
- 🐍 可选融入生肖元素

## 使用方式

### Web应用（推荐）

访问：https://antonia-sz.github.io/blessing-gen/

直接在浏览器中使用，无需安装。

### OpenClaw Skill

```bash
clawhub install blessing-gen
```

使用示例：
```
生成一条春节给妈妈的祝福语
```

### CLI工具

```bash
python3 skill/blessing_gen.py '{"name":"妈妈","festival":"spring","seniority":"elder"}'
```

## 技术栈

- **Web**: Vue 3 + Vite
- **Skill**: Python 3
- **API**: Pollinations.ai（免费）/ 本地模板

## 项目结构

```
blessing-gen/
├── web/              # Web应用
│   ├── src/
│   │   └── App.vue
│   ├── index.html
│   └── package.json
├── skill/            # OpenClaw Skill
│   ├── SKILL.md
│   └── blessing_gen.py
└── README.md
```

## 开发

```bash
# Web开发
cd web
npm install
npm run dev

# Skill测试
cd skill
python3 blessing_gen.py '{"name":"测试","festival":"spring"}'
```

## 发布

- Web应用部署到 GitHub Pages
- Skill发布到 ClawHub

## License

MIT
