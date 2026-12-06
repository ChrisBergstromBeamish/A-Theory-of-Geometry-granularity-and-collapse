### `quadIntegral` (def, P1_Stationary.lean)

sha256 `43299fcf5d69be5659bb5860475f2217a075766c1405f36e6e9f90fc735cb568`

```lean
def quadIntegral (a : ℝ) (b : ℝ → ℝ) (c : ℝ → ℝ → ℝ) (t₀ t₁ x₀ x₁ : ℝ)
    (p q r : ℝ → ℝ → ℝ) : ℝ :=
  a / 2 * ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, (p τ ξ ^ 2 - b τ * q τ ξ ^ 2 - c τ ξ * r τ ξ ^ 2)
```

### `hasDerivAt_quadIntegral_line` (theorem, P1_Stationary.lean)

sha256 `3eb2d4175fb8421cebeae3630bafaf150becf234c2be8825341ea920a966bc9a`

```lean
theorem hasDerivAt_quadIntegral_line (a : ℝ) {b : ℝ → ℝ} {c : ℝ → ℝ → ℝ} (hb : Continuous b)
    (hc : Continuous (Function.uncurry c)) (t₀ t₁ x₀ x₁ : ℝ) {p q r p' q' r' : ℝ → ℝ → ℝ}
    (hp : Continuous (Function.uncurry p)) (hq : Continuous (Function.uncurry q))
    (hr : Continuous (Function.uncurry r)) (hp' : Continuous (Function.uncurry p'))
    (hq' : Continuous (Function.uncurry q')) (hr' : Continuous (Function.uncurry r')) :
    HasDerivAt
      (fun ε => quadIntegral a b c t₀ t₁ x₀ x₁ (fun τ ξ => p τ ξ + ε * p' τ ξ)
        (fun τ ξ => q τ ξ + ε * q' τ ξ) (fun τ ξ => r τ ξ + ε * r' τ ξ))
      (a * ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁,
        (p τ ξ * p' τ ξ - b τ * (q τ ξ * q' τ ξ) - c τ ξ * (r τ ξ * r' τ ξ))) 0 
```

### `integral_pairing_eq_neg_integral` (theorem, P1_Stationary.lean)

sha256 `9f80cdd9f0caff97c7a1dd0c182e0a6ab24c9ba4f25649404009dc89131864ef`

```lean
theorem integral_pairing_eq_neg_integral {b : ℝ → ℝ} {c : ℝ → ℝ → ℝ} (hb : Continuous b)
    (hc : Continuous (Function.uncurry c)) {t₀ t₁ x₀ x₁ : ℝ}
    {y y₁ y₂ y₁₁ y₂₂ d d₁ d₂ : ℝ → ℝ → ℝ}
    (hy₁ : ∀ τ ξ, HasDerivAt (fun t => y₁ t ξ) (y₁₁ τ ξ) τ)
    (hy₂ : ∀ τ ξ, HasDerivAt (fun x => y₂ τ x) (y₂₂ τ ξ) ξ)
    (hd₁ : ∀ τ ξ, HasDerivAt (fun t => d t ξ) (d₁ τ ξ) τ)
    (hd₂ : ∀ τ ξ, HasDerivAt (fun x => d τ x) (d₂ τ ξ) ξ)
    (cy : Continuous (Function.uncurry y)) (cy₁ : Continuous (Function.uncurry y₁))
    (cy₂ : Continuous (Function.uncurry y₂)) (cy₁₁ : Continuous (Function.uncurry y₁₁))
    (cy₂₂ : Continuous (Function.uncurry y₂₂)) (cd : Continuous (Function.uncurry d))
    (cd₁ : Continuous (Function.uncurry d₁)) (cd₂ : Continuous (Function.uncurry d₂))
    (h₀ : ∀ ξ, d t₀ ξ = 0) (h₁ : ∀ ξ, d t₁ ξ = 0)
    (hside : ∀ τ, y₂ τ x₁ * d τ x₁ = y₂ τ x₀ * d τ x₀) :
    ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁,
        (y₁ τ ξ * d₁ τ ξ - b τ * (y₂ τ ξ * d₂ τ ξ) - c τ ξ * (y τ ξ * d τ ξ)) =
      -∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, (y₁₁ τ ξ - b τ * y₂₂ τ ξ + c τ ξ * y τ ξ) * d τ ξ 
```

### `eq_zero_of_integral_mul_prod_eq_zero` (theorem, P1_Stationary.lean)

sha256 `65373ab15e95f4ba0d068281453b848171c36f78773c361f168c3c23dd80f37a`

```lean
theorem eq_zero_of_integral_mul_prod_eq_zero {g : ℝ → ℝ → ℝ}
    (hg : Continuous (Function.uncurry g)) {t₀ t₁ x₀ x₁ : ℝ}
    (h : ∀ φ ψ : ℝ → ℝ, ContDiff ℝ ∞ φ → ContDiff ℝ ∞ ψ → tsupport φ ⊆ Ioo t₀ t₁ →
      tsupport ψ ⊆ Ioo x₀ x₁ → ∫ τ in t₀..t₁, ∫ ξ in x₀..x₁, g τ ξ * (φ τ * ψ ξ) = 0) :
    ∀ τ ∈ Ioo t₀ t₁, ∀ ξ ∈ Ioo x₀ x₁, g τ ξ = 0 
```

### `eq_of_hasDerivAt_quadIntegral_eq_zero` (theorem, P1_Stationary.lean)

sha256 `c965507bff8a34263d9df453c6ad35e4efec6668545bd0b565bcc731d25b42c9`

```lean
theorem eq_of_hasDerivAt_quadIntegral_eq_zero {a : ℝ} (ha : a ≠ 0) {b : ℝ → ℝ}
    {c : ℝ → ℝ → ℝ} (hb : Continuous b) (hc : Continuous (Function.uncurry c))
    {t₀ t₁ x₀ x₁ : ℝ} {y y₁ y₂ y₁₁ y₂₂ : ℝ → ℝ → ℝ}
    (hy₁ : ∀ τ ξ, HasDerivAt (fun t => y₁ t ξ) (y₁₁ τ ξ) τ)
    (hy₂ : ∀ τ ξ, HasDerivAt (fun x => y₂ τ x) (y₂₂ τ ξ) ξ)
    (cy : Continuous (Function.uncurry y)) (cy₁ : Continuous (Function.uncurry y₁))
    (cy₂ : Continuous (Function.uncurry y₂)) (cy₁₁ : Continuous (Function.uncurry y₁₁))
    (cy₂₂ : Continuous (Function.uncurry y₂₂))
    (hstat : ∀ φ ψ : ℝ → ℝ, ContDiff ℝ ∞ φ → ContDiff ℝ ∞ ψ → tsupport φ ⊆ Ioo t₀ t₁ →
      tsupport ψ ⊆ Ioo x₀ x₁ →
      HasDerivAt (fun ε => quadIntegral a b c t₀ t₁ x₀ x₁
        (fun τ ξ => y₁ τ ξ + ε * (deriv φ τ * ψ ξ))
        (fun τ ξ => y₂ τ ξ + ε * (φ τ * deriv ψ ξ))
        (fun τ ξ => y τ ξ + ε * (φ τ * ψ ξ))) 0 0) :
    ∀ τ ∈ Ioo t₀ t₁, ∀ ξ ∈ Ioo x₀ x₁, y₁₁ τ ξ = b τ * y₂₂ τ ξ - c τ ξ * y τ ξ 
```

### `separated_iff` (theorem, P1_Stationary.lean)

sha256 `45fa2eb56e2b6daa5d936e7cef82aec7a6d5e00b7c888a1469c3038e52aa80d5`

```lean
theorem separated_iff {I J : Set ℝ} {b c f f₂ X X₂ : ℝ → ℝ}
    (hf : ∃ ξ₀ ∈ J, f ξ₀ ≠ 0) (hX : ∃ τ₀ ∈ I, X τ₀ ≠ 0 ∧ b τ₀ ≠ 0) :
    (∀ τ ∈ I, ∀ ξ ∈ J, f ξ * X₂ τ = b τ * (f₂ ξ * X τ) - c τ * (f ξ * X τ)) ↔
      ∃ lam : ℝ, (∀ ξ ∈ J, f₂ ξ = -lam * f ξ) ∧ ∀ τ ∈ I, X₂ τ = -(b τ * lam + c τ) * X τ 
```

### `sineCoeff` (def, P2_SineModes.lean)

sha256 `395ca0b7901928a48f7bc3a32a38752b0b25b6cd500da774f8c9178f0c267006`

```lean
def sineCoeff (L : ℝ) (f : ℝ → ℝ) (n : ℕ+) : ℝ :=
  2 / L * ∫ x in (0:ℝ)..L, f x * Real.sin ((n : ℝ) * π / L * x)
```

### `cosineCoeff` (def, P2_SineModes.lean)

sha256 `e8f0febd89d0042e7a09f30fe25a214f3a6bf1a8bee071170ad9ec00d54db72d`

```lean
def cosineCoeff (L : ℝ) (g : ℝ → ℝ) (n : ℕ+) : ℝ :=
  2 / L * ∫ x in (0:ℝ)..L, g x * Real.cos ((n : ℝ) * π / L * x)
```

### `MemH10` (def, P2_SineModes.lean)

sha256 `9658934a9110dc7c833a1dc6a5578798e023c81bc4a7ebe48b03e34ccf312609`

```lean
def MemH10 (L : ℝ) (u : ℝ → ℝ) : Prop :=
  AbsolutelyContinuousOnInterval u 0 L ∧ MemLp (deriv u) 2 (volume.restrict (Ioc 0 L)) ∧
    u 0 = 0 ∧ u L = 0
```

### `IsWeakSol` (def, P2_SineModes.lean)

sha256 `68e304821ca9f632672a57eb2420d91be0215f7407eec95df049d4df38aeed34`

```lean
def IsWeakSol (L b c : ℝ) (y z : ℝ → ℝ → ℝ) : Prop :=
  ∀ φ : ℝ → ℝ, ContDiff ℝ 2 φ → φ 0 = 0 → φ L = 0 → ∀ τ : ℝ,
    HasDerivAt (fun t => ∫ x in (0:ℝ)..L, y t x * φ x) (∫ x in (0:ℝ)..L, z τ x * φ x) τ ∧
    HasDerivAt (fun t => ∫ x in (0:ℝ)..L, z t x * φ x)
      (∫ x in (0:ℝ)..L, y τ x * (b * deriv (deriv φ) x - c * φ x)) τ
```

### `MemH10.memLp` (theorem, P2_SineModes.lean)

sha256 `4ef60556b953f814fc4ea62f7e29b369d1f3b3f86084464640d5ea49e1720cbc`

```lean
theorem MemH10.memLp {L : ℝ} {u : ℝ → ℝ} (hu : MemH10 L u) :
    MemLp u 2 (volume.restrict (Ioc 0 L)) 
```

### `hasSum_sineCoeff_mul` (theorem, P2_SineModes.lean)

sha256 `980695b19559ed0df6e9efaa31c73a8f12add9216a80f2836ee99db9d5edcf63`

```lean
theorem hasSum_sineCoeff_mul {L : ℝ} (hL : 0 < L) {f h : ℝ → ℝ}
    (hf : MemLp f 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L))) :
    HasSum (fun n : ℕ+ => L / 2 * (sineCoeff L f n * sineCoeff L h n))
      (∫ x in (0:ℝ)..L, f x * h x) 
```

### `cosineCoeff_deriv` (theorem, P2_SineModes.lean)

sha256 `21f2f7464ff528cd4860adc4966e96e8a2e49baedd4a5b8eb71c147a195d45f8`

```lean
theorem cosineCoeff_deriv {L : ℝ} {u : ℝ → ℝ} (hu : AbsolutelyContinuousOnInterval u 0 L)
    (h₀ : u 0 = 0) (h₁ : u L = 0) (n : ℕ+) :
    cosineCoeff L (deriv u) n = (n : ℝ) * π / L * sineCoeff L u n 
```

### `sineCoeff_deriv` (theorem, P2_SineModes.lean)

sha256 `2d663254acdaef605db0051c34f341a30934df46a712e44d4d5cfe7e93f55368`

```lean
theorem sineCoeff_deriv {L : ℝ} {g : ℝ → ℝ} (hg : AbsolutelyContinuousOnInterval g 0 L)
    (n : ℕ+) : sineCoeff L (deriv g) n = -((n : ℝ) * π / L * cosineCoeff L g n) 
```

### `hasSum_cosineCoeff_mul` (theorem, P2_SineModes.lean)

sha256 `572662454fc7d03a956332291b7f610f2a3ca35114fb816db5645903cea45937`

```lean
theorem hasSum_cosineCoeff_mul {L : ℝ} (hL : 0 < L) {g h : ℝ → ℝ}
    (hg : MemLp g 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L))) :
    HasSum (fun n : ℕ+ => L / 2 * (cosineCoeff L g n * cosineCoeff L h n))
      ((∫ x in (0:ℝ)..L, g x * h x) - (∫ x in (0:ℝ)..L, g x) * (∫ x in (0:ℝ)..L, h x) / L) 
```

### `hasSum_sineCoeff_mul_deriv` (theorem, P2_SineModes.lean)

sha256 `6f601d55ad8cb886a1de9d474db630010cea9204f33291b5797d84886ad46bc8`

```lean
theorem hasSum_sineCoeff_mul_deriv {L : ℝ} (hL : 0 < L) {y z : ℝ → ℝ} (hy : MemH10 L y)
    (hz : MemH10 L z) :
    HasSum (fun n : ℕ+ => L / 2 * (((n : ℝ) * π / L) ^ 2 * (sineCoeff L y n * sineCoeff L z n)))
      (∫ x in (0:ℝ)..L, deriv y x * deriv z x) 
```

### `exists_sineCoeff_eq` (theorem, P2_SineModes.lean)

sha256 `6a3eae8d0e472fba571070a45fbde82eecd2250e89db0b93887b88f7b29265c0`

```lean
theorem exists_sineCoeff_eq {L : ℝ} (hL : 0 < L) {B : ℕ+ → ℝ}
    (hB : Summable fun n => B n ^ 2) :
    ∃ f : ℝ → ℝ, MemLp f 2 (volume.restrict (Ioc 0 L)) ∧ ∀ n, sineCoeff L f n = B n 
```

### `exists_memH10_sineCoeff_eq` (theorem, P2_SineModes.lean)

sha256 `ab70dfc8a0523ae47f87d4457502a81853eb1aa3cbc5ea416dc6eaddc144284b`

```lean
theorem exists_memH10_sineCoeff_eq {L : ℝ} (hL : 0 < L) {B : ℕ+ → ℝ}
    (hB : Summable fun n : ℕ+ => ((n : ℝ) * π / L) ^ 2 * B n ^ 2) :
    ∃ u : ℝ → ℝ, MemH10 L u ∧ ∀ n, sineCoeff L u n = B n 
```

### `ae_eq_of_sineCoeff_eq` (theorem, P2_SineModes.lean)

sha256 `a3060f1342bc43754a03f1c043171a5ea40e2fdc741d16ea2cef30f17af9eb59`

```lean
theorem ae_eq_of_sineCoeff_eq {L : ℝ} (hL : 0 < L) {f h : ℝ → ℝ}
    (hf : MemLp f 2 (volume.restrict (Ioc 0 L))) (hh : MemLp h 2 (volume.restrict (Ioc 0 L)))
    (heq : ∀ n, sineCoeff L f n = sineCoeff L h n) : f =ᵐ[volume.restrict (Ioc 0 L)] h 
```

### `eqOn_of_memH10_sineCoeff_eq` (theorem, P2_SineModes.lean)

sha256 `cb0f1dd44313cfb2ea4b2efc6031034f402027eb52eef0702c08c9df4db26080`

```lean
theorem eqOn_of_memH10_sineCoeff_eq {L : ℝ} (hL : 0 < L) {y z : ℝ → ℝ} (hy : MemH10 L y)
    (hz : MemH10 L z) (heq : ∀ n, sineCoeff L y n = sineCoeff L z n) : EqOn y z (Icc 0 L) 
```

### `hasDerivAt_sineCoeff_of_isWeakSol` (theorem, P2_SineModes.lean)

sha256 `1d3670bff56836992541fb7755c9d1a7d9bf09d1b40fd29eacbfc833f5802110`

```lean
theorem hasDerivAt_sineCoeff_of_isWeakSol {L b c : ℝ} {y z : ℝ → ℝ → ℝ}
    (h : IsWeakSol L b c y z) (n : ℕ+) (τ : ℝ) :
    HasDerivAt (fun t => sineCoeff L (y t) n) (sineCoeff L (z τ) n) τ ∧
      HasDerivAt (fun t => sineCoeff L (z t) n)
        (-(b * ((n : ℝ) * π / L) ^ 2 + c) * sineCoeff L (y τ) n) τ 
```

### `isWeakSol_of_hasDerivAt_sineCoeff` (theorem, P2_SineModes.lean)

sha256 `91d79d4f2394e47d79a3e43f58cdf6578f08f71d65b404da9b09a1781e6310c9`

```lean
theorem isWeakSol_of_hasDerivAt_sineCoeff {L b c : ℝ} (hL : 0 < L) {y z : ℝ → ℝ → ℝ}
    (hy : ∀ τ, MemLp (y τ) 2 (volume.restrict (Ioc 0 L)))
    (hz : ∀ τ, MemLp (z τ) 2 (volume.restrict (Ioc 0 L)))
    (hbd : ∀ τ₀ : ℝ, ∃ M : ℝ, ∀ᶠ τ in 𝓝 τ₀,
      ∫ x in (0:ℝ)..L, y τ x ^ 2 ≤ M ∧ ∫ x in (0:ℝ)..L, z τ x ^ 2 ≤ M)
    (hode : ∀ (n : ℕ+) (τ : ℝ),
      HasDerivAt (fun t => sineCoeff L (y t) n) (sineCoeff L (z τ) n) τ ∧
        HasDerivAt (fun t => sineCoeff L (z t) n)
          (-(b * ((n : ℝ) * π / L) ^ 2 + c) * sineCoeff L (y τ) n) τ) :
    IsWeakSol L b c y z 
```
