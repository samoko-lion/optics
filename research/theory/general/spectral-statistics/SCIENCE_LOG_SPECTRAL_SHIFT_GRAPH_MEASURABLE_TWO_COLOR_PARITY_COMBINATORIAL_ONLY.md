<!-- Independent mathematical review PASS; classical combinatorial lemma ONLY, not an optical recovery theorem. -->

# Separate combinatorial lemma: measurable two-color pointwise shift flipping on a sufficiently long log interval

**Pure geometric/combinatorial result, no implication of optical identifiability.** Let a,b>0 and W>=a+b. Seek measurable h:[0,W]→{0,1} such that h(x+a)=1−h(x) whenever both points lie in interval, and likewise for shift b, with exact endpoint assignment. Such pointwise measurable coloring exists iff a/b is rational and, in reduced positive-integer ratio a:b=p:q (coprime), both p and q odd. The necessity even holds for shift identities only a.e. No assumptions on actual optical field used here.

Necessity: restrict g(x)=(-1)^h(x) to half-open [0,a+b), identifying its endpoints as a circle of length T=a+b for Lebesgue/Fourier analysis. Rotation by a mod T is x→x+a for 0<=x<b, x→x−b for b<=x<T. Both are valid within admitted log interval (because W>=T); x=b maps to0 and both points present, no dependence on choosing h(T) in circle coordinate. Shift relation gives g(x+a mod T)=−g(x) everywhere (or a.e. if identities a.e.). Then for every integer n the Fourier coefficient satisfies

  (exp(2pi i n a/T)+1) ghat_n=0.

|g|=1 ⇒ not every coefficient zero by L² complete trigonometric Fourier basis. Some integer n thus has phase −1, impossible for irrational a/T. If a=pδ,b=qδ coprime p,q positive integers, a/T=p/(p+q), this requires p+q even (if odd then 2np=(2j+1)(p+q) impossible parity), hence p and q both odd by coprimality. Conversely if p,q both odd, explicit pointwise measurable witness on entire [0,W] is

  h(x)=floor(x/δ) mod 2.

Each shift by a=pδ or b=qδ adds the odd integer p or q to floor exactly (including grid endpoints and any valid pair whose upper point is W). Thus both identities hold whenever the two points lie in the original interval. This sufficient witness works for any W; necessity argument requires W>=a+b and makes no classification for shorter bands.

**Important optical separation.** For known hard-annular compact spectral support, prior author theorem SCIENCE_HARD_ANNULUS_DISCONNECTED_COMPACT_SPECTRAL_SUPPORT_SHIFT_SEPARATION_SCALAR_RECOVERY.md proves actual full-law pure cubic/log sufficiency under compact **closure** shifted-support separation, not merely pointwise color flipping. For two colors covering whole interval at W>=2 min(a,b), both closures cannot satisfy simultaneous disjointness from shifts: closures cover connected interval, a shared point has a neighbor at distance min(a,b), one color closure contains both. Pointwise flipping can survive those closure contacts, yet optical sufficiency fails for some such colorings. At a=b, half-open alternating stripes of width a give exact pointwise flipping, but a full-width first stripe is a contact subband admitting the actual bounded Lebesgue spectral alias (endpoint assignment irrelevant). Thus even the combinatorially legal witness need not identify both scalars. Wider arbitrary noncontiguous/stochastic masks remain unclassified; this lemma gives no arbitrary-mask label minimum or optical lower. No hardware, statistics or optical work. Independent review requested if used.
