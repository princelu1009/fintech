---
tags: [fintech, quiz, portfolio-optimization]
---
# Portfolio optimization

> [!info]- 本章觀念整理
> **1. 把兩資產問題寫成 $w_1$ 的函數**
> - 令 $w_2=1-w_1$，$\mu$ 是 $w_1$ 的一次式，$\sigma^2$ 是 $w_1$ 的二次式（開口向上）。
> - 因為 $\mu$ 和 $w_1$ 一對一，反解 $w_1=\dfrac{\mu-\mu_2}{\mu_1-\mu_2}$ 代入，就得到 $\sigma^2=a\mu^2+b\mu+c$（Q1 第 2 小題的作法）。
>
> **2. 變異數的「配方」寫法**（判斷什麼時候風險能變 0）
> $$\sigma^2=(w_1\sigma_1+\rho\,w_2\sigma_2)^2+(1-\rho^2)\,w_2^2\sigma_2^2$$
> 兩項都 $\ge 0$。$|\rho|<1$ 時第二項 $>0$（除非 $w_2=0$），所以風險不可能是 0；只有 $\rho=\pm1$ 時第二項消失，才有機會讓 $\sigma=0$。
>
> **3. 最小變異數組合的封閉解**（$\sigma_{12}=\rho\sigma_1\sigma_2$）
> $$w_1^*=\frac{\sigma_2^2-\sigma_{12}}{\sigma_1^2+\sigma_2^2-2\sigma_{12}},\qquad \sigma^2_{\min}=\frac{\sigma_1^2\sigma_2^2-\sigma_{12}^2}{\sigma_1^2+\sigma_2^2-2\sigma_{12}}=\frac{\sigma_1^2\sigma_2^2(1-\rho^2)}{\sigma_1^2+\sigma_2^2-2\rho\sigma_1\sigma_2}$$
> 三個特例背起來很好用：
>
> | $\rho$ | $w_1^*$（允許放空） | $\sigma_{\min}$ |
> |---|---|---|
> | $1$ | $\dfrac{\sigma_2}{\sigma_2-\sigma_1}$ | $0$ |
> | $0$ | $\dfrac{\sigma_2^2}{\sigma_1^2+\sigma_2^2}$ | $\dfrac{\sigma_1\sigma_2}{\sqrt{\sigma_1^2+\sigma_2^2}}$ |
> | $-1$ | $\dfrac{\sigma_2}{\sigma_1+\sigma_2}$ | $0$ |
>
> **4. 效率前緣的形狀**
> - $(\sigma^2,\mu)$ 平面：一定是拋物線。
> - $(\sigma,\mu)$ 平面：$|\rho|<1$ 是雙曲線；$\rho=1$ 是直線；$\rho=-1$ 是兩條在 $\sigma=0$ 相交的直線（像「<」）。
> - 效率前緣只取最小變異數點「以上」的那一半（同樣風險下報酬較高的那支）。
>
> **5. 分散的好處**
> $\rho$ 越小，$\sigma^2$ 裡的交叉項 $2w_1w_2\rho\sigma_1\sigma_2$ 越小，同樣報酬下風險越低。$\rho=1$ 時完全沒有分散效果（組合的 $\sigma$ 就是兩者的加權平均）。

> [!note] 核心觀念：兩資產組合
> 權重 $w_1 + w_2 = 1$，相關係數 $\rho_{12} = \dfrac{\sigma_{12}}{\sigma_1 \sigma_2}$：
> $$\mu = w_1\mu_1 + w_2\mu_2, \qquad \sigma^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\rho_{12}\sigma_1\sigma_2$$
> 最小變異數權重：
> $$w_1^* = \frac{\sigma_2^2 - \rho_{12}\sigma_1\sigma_2}{\sigma_1^2 + \sigma_2^2 - 2\rho_{12}\sigma_1\sigma_2}$$

> [!warning] 關於 $\rho = 1$ 的題目
> 上面的公式允許放空（權重可以 < 0 或 > 1）。$\rho = 1$ 時公式會要求放空，才能把風險壓到 0；如果不允許放空，最小風險就是全押風險較小的資產。下面兩種答案都有列，看老師的設定選。

### ==🔴Q1. PO with 2 assets: No correlation==
Asset 1: $\mu_1 = 0.2,\ \sigma_1 = 0.1$；Asset 2: $\mu_2 = 0.3,\ \sigma_2 = 0.2$；$\rho_{12} = 0$。
1. What are the overall $\mu$ and $\sigma$ when $w_1 = 0.4$ and $w_2 = 0.6$? (format $[\mu, \sigma]$)
2. What are $[a, b, c]$ when $\sigma^2 = a\mu^2 + b\mu + c$?
3. What are the overall $\mu$, overall $\sigma$, and $w_1$ for the minimum-variance portfolio? (format $[\mu, \sigma, w_1]$)

(Round to the fourth decimal place.)

> [!success]- 答案：[0.2600, 0.1265]；[5, −2.2, 0.25]；[0.2200, 0.0894, 0.8000]
> 1. $\mu = 0.4(0.2) + 0.6(0.3) = 0.26$；$\sigma^2 = 0.16(0.01) + 0.36(0.04) = 0.016$，$\sigma = 0.1265$。
> 2. 由 $\mu = 0.2w_1 + 0.3(1-w_1)$ 得 $w_1 = 3 - 10\mu$，$w_2 = 10\mu - 2$。
>    $\sigma^2 = 0.01(3-10\mu)^2 + 0.04(10\mu-2)^2 = 5\mu^2 - 2.2\mu + 0.25$
> 3. 拋物線頂點 $\mu = \frac{2.2}{2 \times 5} = 0.22$，$\sigma^2 = 0.008$，$\sigma = 0.0894$，$w_1 = 3 - 2.2 = 0.8$。
>    （驗算：$w_1^* = \frac{\sigma_2^2}{\sigma_1^2 + \sigma_2^2} = \frac{0.04}{0.05} = 0.8$）

> [!abstract]- 詳細推導
> **1. 指定權重：**
> $$\mu=0.4(0.2)+0.6(0.3)=0.08+0.18=0.26$$
> $$\sigma^2=0.4^2(0.1^2)+0.6^2(0.2^2)+0=0.16(0.01)+0.36(0.04)=0.0016+0.0144=0.016$$
> $\sigma=\sqrt{0.016}=0.12649\approx0.1265$。
>
> **2. 把 $\sigma^2$ 寫成 $\mu$ 的函數：**
> $\mu=0.2w_1+0.3(1-w_1)=0.3-0.1w_1\Rightarrow w_1=3-10\mu$，$w_2=1-w_1=10\mu-2$。
> $$\begin{aligned}\sigma^2&=0.01(3-10\mu)^2+0.04(10\mu-2)^2\\&=0.01(9-60\mu+100\mu^2)+0.04(100\mu^2-40\mu+4)\\&=(0.09-0.6\mu+\mu^2)+(4\mu^2-1.6\mu+0.16)\\&=5\mu^2-2.2\mu+0.25\end{aligned}$$
> 驗算：代 $\mu=0.26$，$5(0.0676)-2.2(0.26)+0.25=0.338-0.572+0.25=0.016$ ✓（和第 1 小題一致）。
>
> **3. 最小變異數：** 拋物線 $a\mu^2+b\mu+c$ 的頂點在 $\mu=-\frac{b}{2a}=\frac{2.2}{10}=0.22$，
> $$\sigma^2=5(0.0484)-2.2(0.22)+0.25=0.242-0.484+0.25=0.008,\quad \sigma=\sqrt{0.008}=0.0894$$
> 也可以用頂點公式 $\sigma^2_{\min}=c-\frac{b^2}{4a}=0.25-\frac{4.84}{20}=0.008$。
> $w_1=3-10(0.22)=0.8$。

### Q2. PO with 2 assets: Efficient frontier of line
In PO with 2 assets, when will the efficient frontier reduce to a straight line?

> [!success]- 答案：當 $\rho_{12} = \pm 1$（完全正相關或完全負相關）
> - $\rho = 1$：$\sigma = |w_1\sigma_1 + w_2\sigma_2|$，是連接兩資產的直線。
> - $\rho = -1$：$\sigma = |w_1\sigma_1 - w_2\sigma_2|$，是兩條直線段，在 $\sigma = 0$ 處相交（效率前緣是上面那段）。

> [!abstract]- 詳細推導
> **$\rho=1$：** $\sigma^2=w_1^2\sigma_1^2+w_2^2\sigma_2^2+2w_1w_2\sigma_1\sigma_2=(w_1\sigma_1+w_2\sigma_2)^2$，所以 $\sigma=|w_1\sigma_1+w_2\sigma_2|$。
> 不放空時 $\sigma=w_1\sigma_1+w_2\sigma_2$，和 $\mu=w_1\mu_1+w_2\mu_2$ 一樣都是 $w_1$ 的一次式，所以 $(\sigma,\mu)$ 隨 $w_1$ 在一條直線上移動，兩端點就是兩個資產。
>
> **$\rho=-1$：** $\sigma^2=(w_1\sigma_1-w_2\sigma_2)^2$，$\sigma=|w_1\sigma_1-w_2\sigma_2|$。絕對值裡面是一次式，在 $w_1\sigma_1=w_2\sigma_2$ 時為 0，兩側各是一段直線，所以圖形是兩條在 $\sigma=0$ 相交的直線。
>
> **$|\rho|<1$：** 由配方式 $\sigma^2=(w_1\sigma_1+\rho w_2\sigma_2)^2+(1-\rho^2)w_2^2\sigma_2^2$，$\sigma$ 不是一次式，圖形是彎的（雙曲線）。
>
> 補充：若其中一個資產是無風險資產（$\sigma_2=0$），$\sigma=|w_1|\sigma_1$ 也是一次式，同樣是直線（這就是 capital allocation line）。

### ==🔴Q3. PO with 2 assets: Efficient frontier of line==
What value of $\rho_{12}$ will reduce the efficient frontier to a straight line? (ascending vector format)

> [!success]- 答案：[-1 1]

> [!abstract]- 詳細推導
> 由 Q2：只有 $\rho^2=1$ 時，配方式中的 $(1-\rho^2)w_2^2\sigma_2^2$ 才會消失，讓 $\sigma$ 成為權重的一次式（取絕對值）。所以 $\rho\in\{-1,1\}$，由小到大寫成 [-1 1]。

### ==🔴Q4. PO with 2 assets: Efficient frontier of parabola==
In PO with 2 assets, when will the efficient frontier reduce to a parabola?

> [!success]- 答案：畫在 $(\sigma^2, \mu)$ 平面上時（任何 $\rho$ 都是）
> $\sigma^2 = a\mu^2 + b\mu + c$ 是 $\mu$ 的二次式，所以用變異數 $\sigma^2$ 當橫軸時一定是拋物線。
> 改用標準差 $\sigma$ 當橫軸時，$|\rho| < 1$ 是雙曲線，$\rho = \pm 1$ 退化成直線。
> ⚠️ 推論的答案：題目沒有給選項，如果課堂上有特別定義，以課堂為準。

> [!abstract]- 詳細推導
> 由 Q1 的作法，對任何 $\rho$：
> $$\sigma^2=w_1^2\sigma_1^2+(1-w_1)^2\sigma_2^2+2w_1(1-w_1)\sigma_{12},\qquad w_1=\frac{\mu-\mu_2}{\mu_1-\mu_2}$$
> 把一次式 $w_1(\mu)$ 代進二次式，得到 $\sigma^2=a\mu^2+b\mu+c$，其中
> $$a=\frac{\sigma_1^2+\sigma_2^2-2\sigma_{12}}{(\mu_1-\mu_2)^2}=\frac{\operatorname{Var}(r_1-r_2)}{(\mu_1-\mu_2)^2}\ge0$$
> 所以在 $(\sigma^2,\mu)$ 平面一定是（橫躺的）拋物線。
> 改成 $(\sigma,\mu)$ 平面：$\sigma^2-a(\mu-\mu_0)^2=\sigma^2_{\min}$ 是雙曲線的標準式；$|\rho|=1$ 時 $\sigma^2_{\min}=0$，雙曲線退化成兩條漸近線，就是 Q2 的直線。

### Q5. PO with 2 assets: Zero variance
When will the overall risk go to zero? What are the weights when this happens?

> [!success]- 答案：$\rho_{12} = -1$ 時，$w_1 = \dfrac{\sigma_2}{\sigma_1 + \sigma_2}$，$w_2 = \dfrac{\sigma_1}{\sigma_1 + \sigma_2}$
> $\rho = -1$ 時 $\sigma = |w_1\sigma_1 - w_2\sigma_2|$，令 $w_1\sigma_1 = w_2\sigma_2$ 即可。
> （若允許放空，$\rho = 1$ 且 $\sigma_1 \ne \sigma_2$ 時也能做到：$w_1 = \frac{\sigma_2}{\sigma_2 - \sigma_1}$，$w_2 = \frac{-\sigma_1}{\sigma_2 - \sigma_1}$。）

> [!abstract]- 詳細推導
> 用配方式：
> $$\sigma^2=(w_1\sigma_1+\rho\,w_2\sigma_2)^2+(1-\rho^2)\,w_2^2\sigma_2^2$$
> 要讓 $\sigma^2=0$，兩個平方項都必須是 0：
> - 第二項：$(1-\rho^2)w_2^2\sigma_2^2=0$。在兩資產都有風險、且真的有混合（$w_2\ne0$）時，只能 $\rho=\pm1$。
> - 第一項：$w_1\sigma_1+\rho w_2\sigma_2=0$。
>
> **$\rho=-1$：** $w_1\sigma_1=w_2\sigma_2$，配合 $w_1+w_2=1$：
> $$w_1=\frac{\sigma_2}{\sigma_1+\sigma_2},\quad w_2=\frac{\sigma_1}{\sigma_1+\sigma_2}$$
> 兩個權重都在 0 到 1 之間，不用放空。
>
> **$\rho=1$：** $w_1\sigma_1=-w_2\sigma_2$，$w_1=\frac{\sigma_2}{\sigma_2-\sigma_1}$，$w_2=\frac{-\sigma_1}{\sigma_2-\sigma_1}$，其中一個權重必為負，所以一定要放空。

### ==🔴Q6. PO with 2 assets: Formula for minimum variance==
What are the weights for minimum-variance portfolio? Can you derive them using Lagrange multiplier?

> [!success]- 答案
> 最小化 $\sigma^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\sigma_{12}$，限制 $w_1 + w_2 = 1$。
> $L = \sigma^2 - \lambda(w_1 + w_2 - 1)$
> $\partial L/\partial w_1 = 2w_1\sigma_1^2 + 2w_2\sigma_{12} - \lambda = 0$
> $\partial L/\partial w_2 = 2w_2\sigma_2^2 + 2w_1\sigma_{12} - \lambda = 0$
> 兩式相減：$w_1(\sigma_1^2 - \sigma_{12}) = w_2(\sigma_2^2 - \sigma_{12})$，配合 $w_1 + w_2 = 1$：
> $$w_1 = \frac{\sigma_2^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}, \qquad w_2 = \frac{\sigma_1^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}$$

> [!abstract]- 詳細推導
> **1. 補完代數：** 由 $w_1(\sigma_1^2-\sigma_{12})=w_2(\sigma_2^2-\sigma_{12})$ 與 $w_2=1-w_1$：
> $$w_1(\sigma_1^2-\sigma_{12})=(1-w_1)(\sigma_2^2-\sigma_{12})\Rightarrow w_1(\sigma_1^2+\sigma_2^2-2\sigma_{12})=\sigma_2^2-\sigma_{12}$$
> 即得 $w_1^*$；$w_2^*=1-w_1^*$。
>
> **2. 不用 Lagrange 的作法（直接代入）：** $\sigma^2(w_1)=w_1^2\sigma_1^2+(1-w_1)^2\sigma_2^2+2w_1(1-w_1)\sigma_{12}$，
> $$\frac{d\sigma^2}{dw_1}=2w_1\sigma_1^2-2(1-w_1)\sigma_2^2+2(1-2w_1)\sigma_{12}=0$$
> 整理後得到同一個 $w_1^*$。
>
> **3. 確認是最小值：** $\dfrac{d^2\sigma^2}{dw_1^2}=2(\sigma_1^2+\sigma_2^2-2\sigma_{12})=2\operatorname{Var}(r_1-r_2)\ge0$，開口向上，所以臨界點是最小值。
>
> **4. 最小變異數本身：** 代回去可得
> $$\sigma^2_{\min}=\frac{\sigma_1^2\sigma_2^2-\sigma_{12}^2}{\sigma_1^2+\sigma_2^2-2\sigma_{12}}$$
> （Lagrange 的 $\lambda=2\sigma^2_{\min}$：把兩條偏微分式分別乘 $w_1,w_2$ 相加，左邊是 $2\sigma^2$，右邊是 $\lambda(w_1+w_2)=\lambda$。）
>
> **5. 矩陣版（$n$ 個資產）：** $\min\ \mathbf w^T\Sigma\mathbf w$ s.t. $\mathbf 1^T\mathbf w=1$，得 $\mathbf w^*=\dfrac{\Sigma^{-1}\mathbf 1}{\mathbf 1^T\Sigma^{-1}\mathbf 1}$，$\sigma^2_{\min}=\dfrac{1}{\mathbf 1^T\Sigma^{-1}\mathbf 1}$。兩資產時展開就是上面的公式。

### Q7. Minimum variance with various $\rho$: overall risk
Asset 1: $\mu_1 = 0.2,\ \sigma_1 = 0.3$；Asset 2: $\mu_2 = 0.3,\ \sigma_2 = 0.4$。What is the overall risk (std) at the minimum-variance portfolio when $\rho_{12} = 1,\ 0,\ -1$? (format "d.dd")

> [!success]- 答案：ρ=1 → 0.30（不放空）/ 0.00（可放空）；ρ=0 → 0.24；ρ=−1 → 0.00
> - $\rho = 1$：不放空時全押資產 1，$\sigma = 0.30$；可放空時 $w_1 = \frac{0.4}{0.1} = 4$，$\sigma = |4(0.3) - 3(0.4)| = 0$。
> - $\rho = 0$：$w_1 = \frac{0.16}{0.25} = 0.64$，$\sigma = \frac{\sigma_1\sigma_2}{\sqrt{\sigma_1^2 + \sigma_2^2}} = \frac{0.12}{0.5} = 0.24$。
> - $\rho = -1$：$w_1 = \frac{0.4}{0.7}$，$\sigma = 0$。

> [!abstract]- 詳細推導
> $\sigma_1^2=0.09,\ \sigma_2^2=0.16$。
>
> **$\rho=0$：** $w_1=\dfrac{0.16}{0.09+0.16}=0.64$，$w_2=0.36$。
> $$\sigma^2=0.64^2(0.09)+0.36^2(0.16)=0.036864+0.020736=0.0576,\quad\sigma=0.24$$
> 用公式：$\sigma^2_{\min}=\dfrac{\sigma_1^2\sigma_2^2}{\sigma_1^2+\sigma_2^2}=\dfrac{0.0144}{0.25}=0.0576$ ✓。注意 $0.24<0.30$，分散後風險比單押任一資產都低。
>
> **$\rho=1$：** $\sigma=|w_1(0.3)+w_2(0.4)|$。
> - 不放空：$\sigma$ 是 0.3 到 0.4 之間的加權平均，最小是全押資產 1，$\sigma=0.30$。
> - 可放空：$w_1=\frac{0.4}{0.4-0.3}=4$，$w_2=-3$，$\sigma=|1.2-1.2|=0$。
>
> **$\rho=-1$：** $w_1=\frac{0.4}{0.7}=0.5714$，$w_2=0.4286$，$\sigma=|0.5714(0.3)-0.4286(0.4)|=|0.1714-0.1714|=0$。

### ==🔴Q8. Minimum variance with various $\rho$: weight of asset 1==
Asset 1: $\mu_1 = 0.2,\ \sigma_1 = 0.1$；Asset 2: $\mu_2 = 0.3,\ \sigma_2 = 0.2$。What is $w_1$ at the minimum-variance portfolio when $\rho_{12} = 1,\ 0,\ -1$? (format "d.dd")

> [!success]- 答案：ρ=1 → 1.00（不放空）/ 2.00（可放空）；ρ=0 → 0.80；ρ=−1 → 0.67
> - $\rho = 1$：公式 $w_1 = \frac{\sigma_2}{\sigma_2 - \sigma_1} = 2$（放空資產 2）；不放空則 $w_1 = 1$。
> - $\rho = 0$：$w_1 = \frac{0.04}{0.05} = 0.80$。
> - $\rho = -1$：$w_1 = \frac{\sigma_2}{\sigma_1 + \sigma_2} = \frac{0.2}{0.3} = 0.67$。

> [!abstract]- 詳細推導
> 從通式 $w_1^*=\dfrac{\sigma_2^2-\rho\sigma_1\sigma_2}{\sigma_1^2+\sigma_2^2-2\rho\sigma_1\sigma_2}$ 出發，$\sigma_1=0.1,\ \sigma_2=0.2$：
> - **$\rho=1$：** 分母 $=(\sigma_1-\sigma_2)^2$，分子 $=\sigma_2(\sigma_2-\sigma_1)$，所以 $w_1=\dfrac{\sigma_2}{\sigma_2-\sigma_1}=\dfrac{0.2}{0.1}=2$。數字代入：$\dfrac{0.04-0.02}{0.01+0.04-0.04}=\dfrac{0.02}{0.01}=2$ ✓。
>   不放空時 $w_1\in[0,1]$，$\sigma=0.1w_1+0.2(1-w_1)$ 隨 $w_1$ 遞減，最小在 $w_1=1$。
> - **$\rho=0$：** $\dfrac{0.04}{0.05}=0.80$。
> - **$\rho=-1$：** 分母 $=(\sigma_1+\sigma_2)^2$，分子 $=\sigma_2(\sigma_2+\sigma_1)$，$w_1=\dfrac{\sigma_2}{\sigma_1+\sigma_2}=\dfrac{0.2}{0.3}=0.6667\approx0.67$。數字代入：$\dfrac{0.04+0.02}{0.01+0.04+0.04}=\dfrac{0.06}{0.09}$ ✓。
>
> 觀察：$\rho$ 越小，$w_1$ 越少偏向低風險的資產 1（$2\to0.8\to0.67$），因為負相關時資產 2 本身就能抵銷風險。

### Q9. Minimum variance with various $\rho$: overall $\mu$ and $\sigma$
Same assets as Q8. What are $[\mu, \sigma]$ at the minimum-variance portfolio when $\rho_{12} = 1,\ 0,\ -1$? (fourth decimal place)

> [!success]- 答案
> - $\rho = 1$：不放空 $[0.2000,\ 0.1000]$；可放空（$w_1 = 2$）$[0.1000,\ 0.0000]$
> - $\rho = 0$：$[0.2200,\ 0.0894]$（同 Q1）
> - $\rho = -1$：$w_1 = 2/3$，$[0.2333,\ 0.0000]$

> [!abstract]- 詳細推導
> 用 Q8 的權重代入 $\mu=0.2w_1+0.3w_2$：
> - **$\rho=1$，不放空（$w_1=1$）：** $\mu=0.2$，$\sigma=\sigma_1=0.1$。
> - **$\rho=1$，可放空（$w_1=2,\ w_2=-1$）：** $\mu=0.4-0.3=0.1$，$\sigma=|2(0.1)-1(0.2)|=0$。報酬比兩個資產都低，這是放空換來零風險的代價。
> - **$\rho=0$（$w_1=0.8$）：** $\mu=0.16+0.06=0.22$，$\sigma^2=0.64(0.01)+0.04(0.04)=0.0064+0.0016=0.008$，$\sigma=0.0894$。
> - **$\rho=-1$（$w_1=\frac23$）：** $\mu=\frac23(0.2)+\frac13(0.3)=\frac{0.4+0.3}{3}=0.2333$，$\sigma=|\frac23(0.1)-\frac13(0.2)|=0$。

### Q10. Computation for minimum variance
Same assets as Q8, with $\rho_{12} = 0.2$. What are the weights at the minimum-variance portfolio, and the corresponding $\mu$ and $\sigma$?

> [!success]- 答案：$w_1 = 0.8571,\ w_2 = 0.1429$，$\mu = 0.2143$，$\sigma = 0.0956$
> $\sigma_{12} = 0.2 \times 0.1 \times 0.2 = 0.004$
> $w_1 = \frac{0.04 - 0.004}{0.01 + 0.04 - 0.008} = \frac{0.036}{0.042} = \frac67 = 0.8571$
> $\mu = 0.2(0.8571) + 0.3(0.1429) = 0.2143$
> $\sigma^2 = 0.8571^2(0.01) + 0.1429^2(0.04) + 2(0.8571)(0.1429)(0.004) = 0.009143$，$\sigma = 0.0956$

> [!abstract]- 詳細推導
> **1. 共變異數：** $\sigma_{12}=\rho\sigma_1\sigma_2=0.2(0.1)(0.2)=0.004$。
>
> **2. 權重：** 分子 $\sigma_2^2-\sigma_{12}=0.04-0.004=0.036$；分母 $\sigma_1^2+\sigma_2^2-2\sigma_{12}=0.01+0.04-0.008=0.042$。
> $w_1=\frac{0.036}{0.042}=\frac67=0.8571$，$w_2=\frac17=0.1429$。
>
> **3. 報酬：** $\mu=\frac67(0.2)+\frac17(0.3)=\frac{1.2+0.3}{7}=\frac{1.5}{7}=0.2143$。
>
> **4. 風險（用分數算比較準）：**
> $$\sigma^2=\tfrac{36}{49}(0.01)+\tfrac{1}{49}(0.04)+2\cdot\tfrac{6}{49}(0.004)=\frac{0.36+0.04+0.048}{49}=\frac{0.448}{49}=0.009143$$
> 用封閉解驗算：$\sigma^2_{\min}=\dfrac{\sigma_1^2\sigma_2^2-\sigma_{12}^2}{0.042}=\dfrac{0.0004-0.000016}{0.042}=\dfrac{0.000384}{0.042}=0.009143$ ✓，$\sigma=0.0956$。
>
> 對照 Q8、Q9：$\rho$ 從 0 升到 0.2，$w_1$ 從 0.8 升到 0.857、$\sigma$ 從 0.0894 升到 0.0956，相關性越高分散效果越差。

### ==🔴Q11. Slopes at various conditions(10/30 distraction)==
Asset 1: $\mu_1 = 0.2,\ \sigma_1 = 0.15$；Asset 2: $\mu_2 = 0.3,\ \sigma_2 = 0.25$。What are the slopes of the efficient frontiers when $\rho_{12} = 1$ and $-1$? (format "d.dd")

> [!success]- 答案：ρ=1 → 1.00；ρ=−1 → 0.25
> 斜率指 $\mu$–$\sigma$ 圖（橫軸 $\sigma$）上的 $\Delta\mu / \Delta\sigma$。
> - $\rho = 1$：兩資產連成直線，$\frac{0.3 - 0.2}{0.25 - 0.15} = 1.00$。
> - $\rho = -1$：效率前緣從零風險點走到資產 2，斜率 $\frac{\mu_2 - \mu_1}{\sigma_1 + \sigma_2} = \frac{0.1}{0.4} = 0.25$。
>   （零風險點：$w_1 = 0.625$，$\mu = 0.2375$，$\frac{0.3 - 0.2375}{0.25} = 0.25$ ✓）

> [!abstract]- 詳細推導
> **$\rho=1$：** $\sigma=w_1\sigma_1+w_2\sigma_2$、$\mu=w_1\mu_1+w_2\mu_2$ 都是權重的一次式，圖形是連接 $(0.15,0.2)$ 與 $(0.25,0.3)$ 的線段。
> $$\text{slope}=\frac{\Delta\mu}{\Delta\sigma}=\frac{0.3-0.2}{0.25-0.15}=1.00$$
>
> **$\rho=-1$：** $\sigma=|w_1\sigma_1-w_2\sigma_2|$。
> - 零風險點：$w_1=\frac{\sigma_2}{\sigma_1+\sigma_2}=\frac{0.25}{0.4}=0.625$，$\mu=0.625(0.2)+0.375(0.3)=0.125+0.1125=0.2375$。
> - 從零風險點往資產 2 走（$w_1<0.625$）：$\sigma=w_2\sigma_2-w_1\sigma_1$。用 $w_2=1-w_1$ 寫成 $w_1$ 的函數：
> $$\frac{d\mu}{dw_1}=\mu_1-\mu_2=-0.1,\qquad\frac{d\sigma}{dw_1}=-\sigma_1-\sigma_2=-0.4$$
> $$\text{slope}=\frac{d\mu}{d\sigma}=\frac{-0.1}{-0.4}=0.25$$
> - 另一段（往資產 1 走）斜率是 $-0.25$，那是無效率的下半支，不在效率前緣上。

### ==🔴Q12. Objective functions in portfolio optimization(10/30 distraction)==
For $n$ assets, $\mu = \boldsymbol\mu^T \mathbf w$，$\sigma^2 = \mathbf w^T \Sigma \mathbf w$。What objective functions (with suitable constraints) are commonly used?
1. $\min_{\mathbf w} \mathbf w^T \Sigma \mathbf w$
2. $\max_{\mathbf w} \boldsymbol\mu^T \mathbf w$
3. $\min_{\mathbf w} \mu^2 + \sigma^2$
4. $\max_{\mathbf w} \dfrac{\mu - \mu_0}{\sigma}$
5. $\max_{\mathbf w} \mu - \beta\sigma$, where $\beta > 0$

> [!success]- 答案：1, 2, 4, 5
> 1. ✅ 最小化風險（通常加上目標報酬的限制）
> 2. ✅ 最大化報酬（通常加上風險上限的限制）
> 3. ❌ 最小化報酬沒有意義
> 4. ✅ 最大化 Sharpe ratio（$\mu_0$ 是無風險利率）
> 5. ✅ 報酬減去風險懲罰，$\beta$ 代表風險厭惡程度

> [!abstract]- 詳細推導
> 1. **Markowitz 最小風險：** $\min\ \mathbf w^T\Sigma\mathbf w$ s.t. $\mathbf 1^T\mathbf w=1$（再加上 $\boldsymbol\mu^T\mathbf w=\mu^*$ 就是給定報酬下的最小風險），對每個 $\mu^*$ 解一次，連起來就是效率前緣。
> 2. **最大報酬：** $\max\ \boldsymbol\mu^T\mathbf w$ s.t. $\mathbf w^T\Sigma\mathbf w\le\sigma_{\max}^2$。若沒有風險限制，答案只是全押報酬最高的資產（可放空則無界），所以一定要搭配限制。
> 3. **$\mu^2+\sigma^2$：** 最小化會同時把報酬往 0 壓，和投資目標相反。
> 4. **Sharpe ratio：** 每承擔一單位風險換到的超額報酬，最大化它得到的是 tangency portfolio（從無風險利率畫切線到效率前緣的切點）。
> 5. **Mean–risk trade-off：** $\beta$ 越大越怕風險，解會越靠近最小變異數組合；$\beta\to0$ 則趨向全押最高報酬資產。常見的變形是 $\mu-\frac{\gamma}{2}\sigma^2$（用變異數當懲罰，比較好微分）。

### Q13. Most unlikely users of PO
下列哪一種人最不可能用到投資組合最佳化（portfolio optimization）？
1. 基金經理人
2. 自營商的操盤手
3. 70 歲的退休老人
4. 剛踏入職場的新鮮人
5. 投資上億的上市公司老闆

> [!success]- 答案：4（剛踏入職場的新鮮人）
> 資金少、通常還在累積本金，沒有太多資產需要配置。其他四種人都有大筆資金要分散風險（退休族尤其需要穩定的資產配置）。
> ⚠️ 推論的答案。

> [!abstract]- 詳細推導
> PO 的價值來自「資金夠多、資產夠多」時，透過分散降低風險。逐一看：
> - 基金經理人、自營商操盤手：專業管理大筆資金，PO 是日常工具。
> - 上市公司老闆：資產規模大，需要配置與避險。
> - 退休老人：沒有新的收入，最在乎降低風險、穩定現金流，資產配置非常重要。
> - 職場新鮮人：可投資金額小，交易成本相對高，優先順序通常是存緊急預備金和累積本金，最少用到 PO。
