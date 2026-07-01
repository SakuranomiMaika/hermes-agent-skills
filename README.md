# Hermes Agent Skills

本仓库包含为 [Hermes Agent](https://hermes-agent.nousresearch.com) 开发的技能包（Skills），可直接加载到 Hermes Agent 中使用。

## 技能列表

### 1. classical-chinese-exercises — 中高考文言文练习题

为初高中生提供中高考文言文练习题生成服务，涵盖历年真题风格和热点练习册题型。

- **学段**：中考 / 高考
- **难度**：基础巩固 → 强化训练 → 能力提升 → 真题冲刺
- **题型**：实词解释、虚词辨析、断句、翻译、文意理解、对比阅读、情境式默写等
- **特色**：拍照搜题 + AI 出题练习 + 错题集中巩固 + Hermes 记忆联动

### 2. fortune-expert — 运势顾问（星语）

星座、生肖、八字、塔罗运势顾问服务。

- **星座运势**：今日/本周/本月运势、星座配对、星座×行业适配分析
- **生肖运势**：年度/月度运势、犯太岁指引
- **八字参考**：日主分析、五行平衡
- **塔罗占卜**：78张牌随机抽取、正逆位解读、交互式翻牌页面
- **生日深度分析**：星座分度 + 生命灵数 + 生日花语 + 性格画像
- **星盘排盘**：基于 pyswisseph 的行星位置/宫位/相位计算与解读

## 使用方式

将本仓库克隆或下载到 Hermes Agent 的 skills 目录：

```bash
# 安装单个 skill
cd ~/.hermes/skills
cp -r classical-chinese-exercises education/
cp -r fortune-expert .

# 或在 Hermes 中通过 skill 命令加载
```

然后在 Hermes Agent 中即可通过自然语言调用这些 skill：

- 「出题 — 高考 / 真题冲刺 / 断句 / 3道」
- 「看看我今天的星座运势」
- 「帮我抽三张塔罗牌」
- 「帮我排个星盘，1999年6月15日下午3点，上海」

## 目录结构

```
hermes-agent-skills/
├── README.md
├── LICENSE
├── classical-chinese-exercises/
│   ├── SKILL.md                 # 技能主文件
│   └── references/
│       └── photo-answer-ocr.md  # 拍照答案OCR处理指南
└── fortune-expert/
    ├── SKILL.md                 # 技能主文件
    ├── references/
    │   ├── bazi-reference.md    # 八字参考框架
    │   ├── birthday-analysis.md # 生日深度分析
    │   ├── career-analysis.md   # 星座×行业适配分析
    │   ├── daily-horoscope.md   # 每日/每周运势
    │   ├── natal-chart.md       # 星盘排盘与解读
    │   ├── safety-rules.md      # 安全红线规范
    │   ├── shengxiao-basics.md  # 生肖基础信息
    │   ├── tarot-cards.md       # 78张塔罗牌含义
    │   ├── tarot-reading.md     # 塔罗占卜流程
    │   ├── zodiac-basics.md     # 星座基础信息
    │   ├── zodiac-match.md      # 星座/生肖配对
    │   └── templates/
    │       ├── horoscope-card.html  # 运势卡片模板
    │       └── tarot-flip.html      # 塔罗翻牌模板
    └── scripts/
        ├── audit-consistency.py     # 数据一致性审计
        └── pick-tarot-card.py       # 塔罗牌随机抽取
```

## License

MIT
