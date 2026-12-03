# WAISO-Auth の管理 GUI の定式化

このファイルは、auth が管理 GUI に追加するビューと、ビューが示す件数の式を規定する。記号は [README.md](README.md) の表による。

| ビュー | 内容 | API |
|---|---|---|
| プロファイル | $d$、$\lvert\mathcal{S}_d\rvert$、$\sigma_q$ ごとの $\lvert Q_d \rvert$、検査の名前、$\Phi_d$、$\lvert\Delta_d\rvert$ | /api/waiso-auth/profiles |
| 所見 | 成果物、規則、$z$、$\chi$、$\eta$、扱い、反論の状態。$d$、$\chi$、$z$、$\eta$ で絞る | /api/waiso-auth/findings |
| 依存の木 | $\mathcal{P}$ と $E$ の mermaid の図。ノードに読み込みの順序を書く | /api/waiso-auth/tree |

organize の工程のビューには、$\hat\nu$ と $\nu$ を追加する。件数は、絞りの条件 $\phi$ ごとに、API と $\Sigma$ の値に一致する。

```math
N_{\mathrm{GUI}}(\text{所見}, \phi) = \lvert \mathrm{API}(\text{所見}, \phi) \rvert = \#\{\, f \in \Sigma : \phi(f) \,\}, \qquad
N_{\mathrm{GUI}}(\text{プロファイル}, d, \sigma) = \#\{\, q : d(q) \in \{0, d\},\ \sigma_q = \sigma \,\}
```

依存の木の辺は $E$ に一致し、ノードの順は [tree.md](tree.md)「読み込みの順序」の HARNESSES の列に一致する。
