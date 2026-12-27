# Exceptional touching-chain: existing two-slot central clear-sum mechanism has no bounded null

**Archive v131 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Restricted, analytic method obstruction for independent review. This is NOT a positive distance from the full central Taylor closure and not identification of arbitrary compact source profiles. It rules out the previously successful actual clear-sum-only two-slot Mellin transfer recipe in this exact geometry even when bounded coefficient jumps at band endpoints are allowed. No new slot, fake source jets, numerical work or run.

Fixed known hard annulus rho=sqrt(2)-1, c=1/rho, B1=[1,c], B2=[c²,c³], U=B1∪B2, actual normalized pupil/square, fixed q. Central Taylor null of the actual full annular OTF implies both signed central germs zero, hence actual summed-clear physical field zero by the held same-source signed boundary averaging (cross saturated central). In particular consider the already studied two-slot radial amplitude class E(s,k)=Phi(k)[f_0(s)+|k|² f_1(s)], real bounded coefficient functions supported in U, one nonzero common entire compact-spatial factor Phi (e.g. Tχ). No increase in slot count. On a ray where Phi is not identically zero, actual clear-sum null implies its scalar amplitude field Y(r)=∫[H_c(rs)+rho²H_c(rs/rho)](f0(s)+r² f1(s))ds=0 for all r≥0 by continuity across isolated zeros. All kernels are actual clipped physical kernels.

## 1. Actual Mellin relation and exact endpoint support constraint

Let v=ln s, d=ln c, I1=[0,d],I2=[2d,3d]. Use g_j(v)=e^{(1−2j)v} f_j(e^v), bounded real on union, zero outside. G_j(p)=∫e^(−pv)g_j(v)dv=∫s^{−p−2j}f_j(s)ds entire. The actual clear Mellin ratio from physical overlap H is h_1(p)=H*(p+2)/H*(p)=p(p+1)/[(p+2)(p+4)] for Re p>0; H* positive real there and ratio identity on that half-plane. Fubini and physical scale changes give Y*=H*[(1+rho^(p+2))G0+(1+rho^(p+4))h_1G1]. Vanishing Y implies multiply by denominator and continue whole polynomial/exponential identity from p>0 to all complex p:
    (1+rho² e^(−pd))(p+2)(p+4)G0 + (1+rho⁴ e^(−pd))p(p+1)G1=0.
In actual real log variable v define compact distributions A=(D_v+2)(D_v+4)g0, B=D_v(D_v+1)g1, shift S_d R(v)=R(v−d). Laplace uniqueness (Fourier on imaginary axis for compact distributions) gives
    A+B+S_d(rho² A+rho⁴ B)=0.                            (1)
No physical source spectral atoms allowed; A,B here are mathematical distribution derivatives of ordinary bounded g. Both A,B supported in I=I1∪I2. Therefore A+B supported in I∩(I+d)={d,2d,3d}, and rho²A+rho⁴B supported in I∩(I−d)={0,d,2d}. Since rho²!=rho⁴, A,B each supported in the four endpoints. In each open band both corresponding ODEs homogeneous, hence g0=a e^(−2w)+b e^(−4w), g1=c0+d0 e^(−w) in local coordinate w∈(0,d), by elementary regular distributional ODE uniqueness (or first-order matrix). Bounded spectral coefficients can have jumps at band endpoints; we keep their actual delta and delta' derivative terms in (1).

## 2. Literal endpoint jump matching forces all two-slot coefficients zero

For each band write lower endpoint two-vectors A_L=(g0,g0'+6g0)|_L and B_L=(g1,g1'+g1)|_L using inward ordinary limits. Vector entries are coefficients of δ' and δ in the distributions A,B at the lower endpoint (derivative formula for extension by zero). At upper endpoint use negative of corresponding inward values, A_U=−T0 A_L,B_U=−T1 B_L, where propagation across the length d in the two explicit homogeneous solutions gives
    T0 = [[2rho^4−rho², (rho²−rho^4)/2],
          [4rho^4−4rho², 2rho²−rho^4]],
    T1 = [[rho,1−rho],[0,1]].
Check T0 exactly by setting A=(a+b,4a+2b), solving a=(A2−2A1)/2,b=(4A1−A2)/2, evaluating with e^-2d=rho²,e^-4d=rho⁴. T1 by B=(c0+d0,c0), upper value (c0+rho d0,c0). A_U,B_U negative due actual derivative jumps to zero on spectral complement, no periodic or fake boundary convention.

At first lower endpoint v=0, no shifted terms, so B_L1=−A_L1. At v=d, (1) gives
    −T0 A_L1−T1 B_L1+rho² A_L1+rho⁴ B_L1=0,
equivalently M A_L1=0 with M=T1−T0+(rho²−rho⁴)I. Independently expanding:
    M11=rho+2rho²−3rho⁴, M12=1−rho−(rho²−rho⁴)/2,
    M21=4rho²−4rho⁴, M22=1−rho²,
    det M=(1−rho²)[rho−2rho²+4rho³−rho⁴−2rho⁶]>0.
Indeed exceptional rho<1/2 so rho−2rho²>0 and rho³(4−rho−2rho³)>0. Hence A_L1=B_L1=0, actual homogeneous functions vanish throughout I1. At second lower endpoint 2d, shifted terms from I1 now zero; identical two endpoint equations for I2 force both homogeneous functions zero there as well. Values at endpoints irrelevant ν-null. Thus f0=f1=0 a.e.

## Scope

No nontrivial bounded actual two-slot central-null of this particular common-spatial-factor Mellin class at these exact touching log bands, even though a different wide overlap geometry allowed clear-only two-slot covariance transfer. The earlier construction's R and shifted R interior supports cannot coexist here; the actual endpoint-jump calculation also rules out simply allowing jumps to repair that method. This does NOT prove arbitrary actual central nulls absent, no separation/distance from the CENTRAL closed Taylor subspace, no fixed-R raw moment membership or full observation result. General compact conditional Fourier factors are not confined to two polynomial radial slots; do not upgrade a restricted no-go to rank or universal inverse. The requested actual continuous separator of the entire central Taylor closure was not found. No execution.
