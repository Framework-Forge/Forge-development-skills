# Otimização / Optimization

**PT** — Registre uma linha de base em repouso, em uso e após sair, com mesmo local, população, duração e configurações. Separe CPU por recurso, tempo de callback, quantidade de consultas, mensagens NUI, bytes replicados e entidades. Sem medições, declare hipóteses. Localize polling por quadro, leitura repetida de SQL, scans globais e payloads idênticos.

Use um produtor por chave, atualizações por mudança, revisão de snapshot, consultas limitadas e limpeza de inscrições. Deixe por quadro somente o que depende de desenho ou controle naquele quadro. Em veículos publique apenas a chave alterada. Nunca mova as projeções veiculares para cache para reduzir tráfego.

**EN** — Measure idle, active and post-exit under comparable conditions. Separate resource CPU, callback time, queries, NUI messages, replication bytes and entity count. Identify repeated SQL, polling, duplicate messages and global scans. Keep one producer per key, update on change, bound queries, dispose subscriptions and reserve per-frame work for immediate input or drawing. For vehicles publish only changed bag keys. Re-run the same scenario and check latency, correctness and memory. Without profiler data, label the expected gain as a hypothesis.

[FiveM profiler](https://docs.fivem.net/docs/scripting-manual/debugging/using-profiler/) · [Regressões / Regressions](review.md).
