<picture><source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg"><img src="assets/header-light.svg" width="846" alt="Li Yi. Industry Solutions Architect at AWS, automotive and manufacturing. Before: financial services builder at AWS, NLP engineer at Xueqiu. Part-time PhD at BLCU."></picture>

I build LLM agents for industries where a wrong answer is expensive, and I study how meaning is structured in Chinese text.

At AWS I design AI systems for automotive and manufacturing customers. Before that I built agents for investment research, customer due diligence and insurance claims. I spent four years at Xueqiu (雪球), an investor community, training a finance language model and building its knowledge graph, search and content moderation.

I'm also a part-time PhD student at Beijing Language and Culture University ([@lcclab-blcu](https://github.com/lcclab-blcu)). My research is on semantic dependency parsing: teaching LLMs to do it, and using it to compress what they read.

### `$ tree projects`

<pre>
finance/
|-- <a href="https://github.com/IanLiYi1996/us-stock-investment-team">us-stock-investment-team</a>   five agents that research US stocks, trade and audit
|-- <a href="https://github.com/IanLiYi1996/agent-pay-demo">agent-pay-demo</a>             an agent that pays for content itself, over x402
`-- <a href="https://github.com/IanLiYi1996/fund-data-daily-fetch">fund-data-daily-fetch</a>      daily fund, index and macro data into S3

research/
|-- <a href="https://github.com/IanLiYi1996/research-skills">research-skills</a>            Claude Code plugin: papers, data, experiments, LaTeX
|-- <a href="https://github.com/IanLiYi1996/ai-research-harness">ai-research-harness</a>        starter kit for doing research with AI agents
`-- <a href="https://github.com/IanLiYi1996/algoops-demo">algoops-demo</a>               an agent that benchmarks models before trusting claims

tools/
|-- <a href="https://github.com/IanLiYi1996/cap-selfhost">cap-selfhost</a>               Cap on AWS, plus asking a recording what was said
`-- <a href="https://github.com/IanLiYi1996/slide-forge">slide-forge</a>                make slide decks by chatting with Claude
</pre>

### `$ cat papers`

- [From Prompting to Reinforcement Learning: A Progressive Pathway for LLM-Based Chinese Semantic Dependency Parsing](https://doi.org/10.3724/2096-7004.di.2026.0416) · Data Intelligence, 2026 · first author
- [SDP-Compress: Semantic Dependency Guided Context Compression for Large Language Models](https://doi.org/10.3724/2096-7004.di.2026.0417) · Data Intelligence, 2026 · first author
- [A Structure-aware Approach Leveraging Semantic Relevance Graph for Annotation Alignment of Chinese Classics](https://doi.org/10.1145/3725733) · ACM TALLIP, 2025
- [Construction of a General Lexical-Semantic Knowledge Graph](https://doi.org/10.1007/978-3-030-81197-6_39) · CLSW 2020 · first author

### `$ tail notes`

I read AI papers and write about them in Chinese in my [research journal](https://ianliyi1996.github.io/personal-research-journal/).

<!-- notes:start -->
- [边跑边拦：小模型实时监控 agent，便宜很多，但误报也多（Catching Schemers in the Act 深读）](https://ianliyi1996.github.io/personal-research-journal/#/research-notes/2026-12-30-blog-online-scheming-monitors) · 2026-12-30
- [模型能凭权重的舍入误差决定要不要藏拙（Persistent Sandbagging 深读）](https://ianliyi1996.github.io/personal-research-journal/#/research-notes/2026-12-29-blog-quantization-sandbagging) · 2026-12-29
- [LLM agent 听同伴怎么劝，不看同伴怎么做（A fishy gamble 深读）](https://ianliyi1996.github.io/personal-research-journal/#/research-notes/2026-12-28-blog-fishy-gamble) · 2026-12-28
- [深读：让 GPT-6.3 Astra 写一个不含神经网络的 ImageNet 分类器，准确率 66%，超过 AlexNet](https://ianliyi1996.github.io/personal-research-journal/#/research-notes/2026-12-27-blog-beating-neural-nets-with-code) · 2026-12-27
- [深读：GPT-6.3 Astra 怎么给视频省 token——只靠 API 计费数字把压缩算法反推出来](https://ianliyi1996.github.io/personal-research-journal/#/research-notes/2026-12-26-blog-astra-video-compression) · 2026-12-26
<!-- notes:end -->
