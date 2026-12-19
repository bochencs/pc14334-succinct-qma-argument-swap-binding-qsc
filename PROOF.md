# A succinct quantum argument by comparing successive measurement reports

## Result

**Theorem.** Succinct swap-binding quantum state commitments suffice for an interactive argument for every QMA promise problem in the plain model. On instances of size $n$ the total communication and the verifier's quantum gate count are bounded by a fixed polynomial in the security parameter $\lambda$ and $\log(2+n)$. The verifier also uses polynomial classical time. Completeness is perfect in the ideal circuit convention. Soundness error against polynomial-size quantum provers can be made negligible. The honest prover is efficient given polynomially many copies of a valid witness for the QMA verification relation specified below.

The assertion is an implication between primitives. Use computational security against quantum circuits with auxiliary quantum input, with the same convention for the premise and the conclusion. As usual $n$ may be bounded by any polynomial in $\lambda$, and the polynomial bounding communication and quantum work does not depend on that bound. There is no ideal oracle, shared setup, preshared entanglement or quantum PCP hypothesis.

The construction follows the blockwise measurement idea of [Sun and Vidick](https://arxiv.org/pdf/2606.09588). Each block has its own commitment. A check ends the interaction. In the analysis a polynomial-time experiment estimates a logical bit at any one cut of the protocol. To compare two such estimates we extract only the trees unchanged between the cuts. In particular **the commitment handed back in a transition is never protected by the binding game for that transition**. The comparison uses two separate experiments on a common input state. It requires neither an online extractor nor two simultaneous readings of a quantum state.

## 1. Preliminaries

All Hilbert spaces are finite dimensional. A projection $P$ has binary test unitary $P\otimes X+(I-P)\otimes I$ on a flag, with $X$ the bit flip. Measuring the flag initialized to zero implements the Lüders measurement. Computations with coin tosses and intermediate measurements can be implemented coherently by retaining all records. Inverse operations refer to these purified implementations. We state the external theorems used below with their required interfaces.

### Two target predicates

By [Grewal and Rudolph, Corollary 1.4](https://arxiv.org/pdf/2609.13032) and [Ma and Natarajan](https://arxiv.org/pdf/2509.24390), a QMA-complete promise problem has a list of $m$ local forbidden projections on qubits, each diagonal in the global computational ($Z$) or Hadamard ($X$) basis. In a yes instance their common kernel contains a unit vector. In a no instance their sum is at least $\gamma I$ for a specified inverse-polynomial lower bound $\gamma>0$. Use the ordinary polynomial-time classical many-one reduction. The witness for this relation is such a unit vector.

In each basis $b$ let $P_b$ pass precisely the strings violating none of that basis's constraints. In a no instance $m(2I-P_X-P_Z)\succeq\gamma I$, since the sum in each basis is at most $m(I-P_b)$. For projections $P,Q$ one has $\|P+Q\|\le 1+\|PQ\|$, with equality if both ranges are nonzero. Indeed the map from the external direct sum of the ranges sending $(u,v)$ to $u+v$ has squared norm $\|P+Q\|$, and the maximum absolute overlap of unit vectors in those ranges is $\|PQ\|$. Thus $\|P_XP_Z\|\le 1-\gamma/m$, reducing $\gamma$ if necessary. Take $h=\lceil m/\gamma\rceil$ copies. The classical predicate $f_b$ checks every constraint of type $b$ in every copy. Its acceptance projection is $P_b^{\otimes h}$. For every state, including entanglement among copies, measuring in a uniform basis and applying $f_b$ accepts with probability at most
$$
 \tfrac12(1+\|P_XP_Z\|^h)\le (1+e^{-1})/2<3/4.                 \tag{1}
$$
Yes witnesses in tensor product pass with certainty. Extra logical qubits may be ignored.

### Encoding and correction

Use [Nguyen and Pattison, Definition 3.2 and Theorem 3.3](https://arxiv.org/pdf/2411.03632) for an explicit bounded-growth family of binary CSS quantum LDPC codes. They have constant rate, inverse-polylogarithmic relative distance, inverse-polylogarithmic local testability, and efficient correction of arbitrary Pauli errors of inverse-polylogarithmic relative weight. The last assertion uses their sequential decoder with zero syndrome noise and zero residual reduced weight. Select length $M=\operatorname{poly}(n)$ sufficient for the logical qubits above. A fixed large minimum length may be imposed by padding.

Write $H_Z,H_X$ for the respective rows of $Z$ and $X$ checks, with $H_Z H_X^\top=0$. The possible basis strings of a code state lie in $C_b=\ker H_b$. The logical label of $c\in C_b$ is its class modulo the row space of the other matrix, in dual quotient bases. Indeed, the computational logical basis consists of uniform coset superpositions of the $X$ row space in $C_Z$. Taking their binary Fourier transform gives the dual description in the other basis by character orthogonality. Encoding uses Gaussian elimination, Hadamards on the uniform summands, and a reversible linear map.

Use a uniform row check in basis $b$, possibly with zero rows for padding. There are constants $C\ge1$ and inverse-polylogarithmic positive bounds $\kappa,\tau\le 1$ with the following properties.

* A word $y$ is rejected with probability at least $\kappa\,d(y,C_b)/M$, where $d$ denotes Hamming distance. Each coordinate is queried with probability at most $C/M$. These are the syndrome form of local testability and bounded check incidence. After deleting zero rows there are linearly many rows of each type. Indeed, if column $j$ is untouched then the unit vector $e_j$ belongs to $C_b$, hence to the opposite row space since the quantum distance exceeds one. Thus the number of touched columns is at least the logical dimension, which is linear in $M$. Bounded check weight gives the required lower bound and bounded incidence gives the upper bound. Padding to a common linear number of tests only changes the constants. Equivalently, the syndrome bound follows by applying the quantum test to a code state with the Pauli error specified by $y$, whose distance to a zero syndrome is $d(y,C_b)$.
* There is a polynomial-time decoder $D_b$ with $D_b(c+e)$ equal to the logical label of $c$ whenever $|e|\le\tau M$. Indeed use the correction for syndrome $H_b e$ with the other syndrome set to zero. The residual bit error is a stabilizer by the cited single-shot guarantee. Off this promise, replace any inconsistent correction by a fixed linear system solution for the syndrome. Thus $D_b(y)$ always returns the class of $y+u_b(H_b y)$, for a fixed syndrome function $u_b$.

One channel on an arbitrary physical state reproduces the two decoded logical marginals. Measure the commuting CSS syndromes, correct with $X^{u_Z(s_Z)}Z^{u_X(s_X)}$, and undo the encoding. In basis $b$ the final logical-label projection pulled back through the correction on a syndrome sector selects exactly the strings with the given $D_b$ label. These label projections commute with both sets of checks, because shifts by the opposite rows preserve the syndrome and coset. Hence summation over the syndrome measurement leaves those probabilities unchanged. In particular (1) holds for the mean acceptance of $f_b(D_b(y))$ on a physical state measured in basis $b$.

### Proximity

For each $b$ form the ordinary classical circuit testing
$$
  c\in A_b:=\{c\in C_b:f_b(D_b(c))=1\}.
$$
Use the classical circuit-value PCP of proximity of [Ben-Sasson, Goldreich, Harsha, Sudan and Vadhan, Theorem 7.2 and §2.1](https://home.ttic.edu/~prahladh/papers/BGHSV1/BGHSV2006.pdf), with logarithmic randomness and polylogarithmic decision complexity. With proximity $\tau/3$ (shrink $\tau$ to the permitted range), it has perfect completeness, polynomial proof length, efficient proof generation and verification, nonadaptive polylogarithmically many bit queries, and rejection at least $\nu$ for an inverse-polylogarithmic $\nu>0$ whenever $d(y,A_b)>\tau M/3$, for every proof. Distance to the empty set is infinite. We need only a polynomial-time classical decision after the queried bits have been measured.

### Commitment interface

Use a public unitary $U$ taking a message and zero ancilla to a commitment $C_{\rm node}$ and opening $D_{\rm node}$. The node validity projector is $\Pi=U(I\otimes|0\rangle\langle0|)U^\dagger$. By [Gunn, Ju, Ma and Zhandry (GJMZ), Definition 4.4 and Theorem 5.6](https://arxiv.org/pdf/2210.05138), a succinct swap-binding commitment can be made to take $2s$ message qubits to $s$ commitment qubits with all register lengths and circuit sizes polynomial in $\lambda$. Use a binary tree padded to a power of two. A leaf holds one physical qubit and ignored padding, and an internal message is its two children's commitments. The root alone is sent. To open a set of positions supply the opening registers of the union of their paths. Decode from root toward leaves and check all node ancillas. Measure the relevant qubits only upon validity. Returning a root permits the honest committer to invert the entire encoding.

Here is the precise oracle swap-binding result we use, GJMZ Definition 6.1 and Theorem 6.2. Given a valid pair, the challenger keeps the commitment and returns the opening. Secretly it either does nothing or, in the decoded representation, swaps the message into hidden zero storage. On each subsequent oracle call with the opening and external registers, it does nothing on the invalid subspace. On the valid subspace it implements a specified efficient unitary on the original message and external registers in the decoded representation, then re-encodes. In the swap case this uses the hidden original message. In neither case are the commitment, opening or check ancilla direct arguments of that unitary. The two experiments are computationally indistinguishable. A single multiplexed unitary realizes a polynomial family of controlled operations and inverses. This oracle occurs solely in a security reduction. Succinct swap binding follows already from short-key one-time quantum encryption (GJMZ Theorem 5.3 and Appendix C).

To locate the assumption, the underlying swap-binding game is the experiment above with no later oracle calls. The sender may submit an arbitrary pair, which is checked for validity before the challenge, with a failed check contributing no distinguishing advantage. The reduction from short-key encryption prepares a uniform coherent key, applies the corresponding unitary encryption to the message, and uses the key register as commitment and the ciphertext as opening. After successful validation the decoded key ancilla is fixed. Tracing out the re-encoded key therefore gives the sender precisely a one-time encryption of the original message or of zeros, including its residual side information. This proves binding by one-time security, with compression when the key is shorter than the message.

Post-quantum one-way functions suffice for this premise by the quantum-secure pseudorandom generator implication used in GJMZ Claim 5.4. Expand a key of $s$ bits to $4s$ bits, split this into two $2s$-bit halves and apply the corresponding Pauli bit and phase masks on $2s$ qubits. Replacing the generator output by uniform bits changes the outcome of any efficient distinction negligibly by the generator guarantee. Averaging the phases removes off-diagonal entries in the message basis and averaging the translations makes the result maximally mixed and independent of any side information. The converse implication from succinct swap binding to one-way functions is not known. This is the sense of weakness in the question. No unrelativized separation is required or claimed.

## 2. Protocol

Take $r=\lceil 24C/(\kappa\tau)\rceil$, increasing the minimum $M$ so $M\ge r$. Partition the coordinates into $r$ nonempty consecutive blocks of sizes at most $\lceil M/r\rceil\le 2M/r$. Each block has relative size at most $\tau/8$, and the probability a row check touches a given block is at most $\kappa\tau/6$. These parameter bounds may use fixed effective inverse-polylogarithmic lower bounds throughout.

1. The prover encodes the tensor witness and sends a separate root for each block. The verifier then sends a uniform $b\in\{X,Z\}$.
2. At cut $i$ the first $i$ roots represent computational-basis reports. The remaining roots represent the physical qubits to be measured in basis $b$. To advance from $i$ to $i+1$, the verifier gives back only root $i+1$. The prover decodes that block, measures it in basis $b$, and sends a fresh root for the resulting report. As part of the last transition it also sends a separate tree root for the proximity proof of the report's membership in $A_b$.
3. The verifier secretly selects one of $2(r+1)+1$ tests uniformly. The possibilities at each cut are a uniform coordinate opening with only validity checked and a uniform CSS row check. One additional test at the last cut is the proximity check. Advance only until the selected cut, then request the designated openings. Reject on any validity failure. For a row check, measure the report coordinates in $Z$, other coordinates in $b$, and test the parity. For proximity, read the specified report and proof bits in $Z$ and use the classical verifier. End the interaction.

Only the cut reached and the final opening request disclose the test. All continuation choices until that request are independent of the prover's messages. Model each message as fixed-size, with a designated reject response for an explicit abort, or replace an abort by arbitrary messages for an upper bound. The honest partial reports and remaining physical coordinates measured in the chosen basis have the same distribution as a single measurement in that basis. Thus every row check succeeds and the final report belongs to $A_b$, proving completeness. The communication and quantum work are bounded by $\operatorname{poly}(\lambda)$ times the number of roots and queried paths times $O(1+\log M)$. The verifier samples tests, computes queries and checks predicates classically.

## 3. Repeating a binary test on one state

For efficiently controlled projectors $P_q$ with efficiently coherently samplable question law, let $p(\rho)=\mathbb E_q\operatorname{tr}(P_q\rho)$. Given one state $\rho$, polynomial iteration bound $T$ and inverse-polynomial accuracy $\delta$, one can perform $T$ iterations whose mean win probability is at least $p(\rho)-\delta$. An iteration estimates the value, samples a fresh question, performs the binary projective test and repairs the state. Access to the projections, including during estimation and repair, is by controlled binary test unitaries alone. The guarantee holds for arbitrary input states, including arbitrary values in a strategy's private workspace.

Use [Chiesa, Ma, Spooner and Zhandry (CMSZ), Lemmas 4.9 and 4.10](https://arxiv.org/pdf/2103.08140). In their notation the winning projector is the direct sum of $P_q$ over $q$, with the two constant dummy questions used in their estimator. The sampler prepares the square-root superposition of question probabilities, keeping any random seed if necessary. Equivalently take the seed as question. Their proofs use only these projections and the projection onto the initial sampler state. For estimation parameters $\xi,d$, the estimate lies in $[-1/2,3/2]$, is unbiased, leaves the expected value decreased by at most $d$, and two successive estimates differ by at most $\xi$ except with probability $d$.

After an estimate $p_i$ and binary outcome $k$, repair uses the projection obtained by conjugating the interval test $[p_i-\xi,p_i+\xi]$ by coherent estimation, and the projection onto outcome $k$ with estimation ancilla zero. It applies the first, then alternates the second and first until success of the first or $R$ pairs, then applies coherent estimation and discards its workspace. By the repair lemma for two outcomes the next estimate differs from $p_i$ by at most $2\xi$ except with probability
$$
  \beta=2(d+1/R)+4\sqrt d .
$$
This holds on average over the measurements of the iteration, for any state entering it and any fixed fresh question. Consequently $\mathbb E p_{i+1}\ge\mathbb E p_i-2\xi-2\beta$ and the actual win probability is at least $\mathbb E p_i-d$. Taking $z=\delta/(100T)$, $\xi=z,d=z^2,R=\lceil 1/z\rceil$ proves the stated bound. The estimator uses $O(\xi^{-2}\log(2/d))$ controlled tests including its bounded extension. The total worst-case controlled call count is $O(T(R+1)\xi^{-2}\log(2/d))$. All these procedures admit strict polynomial-size purifications. We work with exact sampler notation. Uniform choices from non-power-of-two sets can use a bounded number of rejection attempts with negligible fallback probability, including a coherent implementation using seeds. This perturbs polynomially many calls negligibly, as does approximation of elementary gates to exponentially small operator error.

## 4. Extraction with additional tests

Consider a forest of **protected** commitments. All other registers, possibly including other roots, are outside registers. We give an extension of the GJMZ extraction argument to additional measurements. It will be essential that these measurements have a restricted implementation.

A path operation, on fixed paths, decodes their union and applies an efficient operation on the exposed leaf messages and specified outside registers conditional on every node of the union being valid, then inverts the decoding. On invalid inputs the whole operation is identity. The operation between decoding and its inverse never acts on an opening or validity wire. A circuit may use path operations, their coherent controls with paths selected by unchanged question wires, and arbitrary gates on outside registers. In particular the opening response may be computed and uncomputed outside. There is no other access to protected roots. All circuit descriptions and numbers of uses are polynomial. To make this syntactic also on arbitrary work states, one may multiplex elementary path operations by enumerating physical coordinates for single-coordinate queries. Unused index values act as the identity.

There are two kinds of tests, each a projector with a controlled binary test unitary.

* **Direct.** For each fixed question prepare a response reversibly on outside registers, decode fixed paths, require all their validity conditions and a projection on leaf messages and other outside data, and undo those preparatory operations after computing the flag. An empty path set is allowed.
* **Additional.** Conjugate a binary flag projection on an outside wire by any circuit of the preceding restricted form. This can include a full coherent execution of another experiment. Its private work registers are part of the state, so this specifies a projector even for dirty workspace. Complements are allowed.

An archive is a prefix-closed set $E$ of nodes with message registers in separate storage. For every path operation use the following modified decoding. At each decoded node in $E$, exchange the decoded message with the archive slot before descending. Undo these exchanges with the inverse decoding. Gates outside the trees never use the slots directly. This convention defines the augmented test $P_{q,E}$ on every state by circuit substitution. In particular the additional circuit remains unitary and its conjugated flag is still a projection.

**Extraction lemma.** Write $B$ for the number of protected leaves, including padding. On any efficient input ensemble with initial mean acceptance $p$, there is a polynomial-time ensemble of archives and states such that, with a fresh question,
$$
 \mathbb E\operatorname{tr}(P_{q,E}\rho_E)\ge p-\delta-\operatorname{negl}(\lambda),
 \qquad
 \Pr[\text{direct win using an unarchived protected leaf}]\le B/T.       \tag{2}
$$
Here and below the probabilities include the archive distribution and the test mixture. Arbitrary permitted auxiliary inputs can be included in the starting state.

**Proof.** Start with no archived nodes. Use Section 3 with the current augmented tests. Immediately after each direct win and before repair, archive every newly reached node. In symbols, if $S$ contains the tested paths and $R_{q,E}$ denotes response preparation followed by augmented decoding, apply
$$
                   R_{q,E\cup S}^\dagger R_{q,E}
$$
with unused storage zero, then replace $E$ by $E\cup S$. Thus in the decoded picture the newly opened messages are moved to storage and fresh zeros are substituted. Use the updated tests in repair and from then on. No storage update is made for an additional test. Output the state just after estimation and before drawing the actual question of a uniformly random iteration. Each direct win with a missing leaf adds at least one such leaf, proving the second bound by counting on a full run.

For the first bound order nodes with ancestors before descendants. Hybrid $k$ archives only nodes among the first $k$ (use $E\cup(S\cap[k])$ in the inverse above). Compare hybrids $k-1$ and $k$. They agree until a direct win first reaches node $k$. At that instant all tested validity projections succeeded. Use the decoded picture, in which insertion of storage exchanges for eligible ancestors has located the incoming commitment of $k$ on a child wire. Reverse the decoding below $k$ and at $k$, giving a valid commitment-opening pair at $k$. Submit it to the oracle swap-binding game. This implements precisely the choice between the two storage rules there. The challenger keeps the incoming commitment and returns the opening. Continue the inverse above on the other nodes. The hidden commitment remains at rest in the archived parent's corresponding child slot, or at the root if $k$ is a root.

More explicitly, incoming commitment wires in an archived parent's stored message are used in place by naming those wires as the children rather than physically routing them through swaps. In the inverse that newly archives the parent, the two child wires become its archive by relabeling, while the zero storage wires take their place in re-encoding the parent. Subsequent decoding of the parent uses only the substituted message to check parent validity and continues on the stored child wires. In particular a sibling path never needs the hidden wire. The opening register at $k$ is returned and may be acted on as usual outside path operations.

For a later path operation reaching $k$, decode down to but excluding $k$. Other disjoint paths can be decoded independently. Invoke the oracle with the designated opening. The unitary on the original message and external registers performs all descendant decodings, applies the desired operation conditional on **all other** validity checks, and inverts the descendant decodings. It uses neither the incoming commitment nor the opening nor the check ancilla of node $k$ as arguments. The oracle itself gates by validity at $k$, so the operation is identity on an invalid path as required. Undo the external decodings. No descendant of $k$ is eligible for archiving in either hybrid. Later archive updates at other nodes therefore act on disjoint branches, with unchanged eligibility of the ancestors of $k$ already archived. For a direct win reaching $k$ the unchanged subtree's forward and inverse decoding in the update cancel. The reduction can omit them. This proves the simulation also for updates.

All path choices and gate selectors may be coherently controlled, using a multiplexed oracle as in Section 1. The simulation handles estimation, repair, and both directions of every additional circuit, gate by gate. No control needs to test whether $k$ itself is archived, except for the message substitution implemented by the oracle. The success statistic is the win bit of a uniform iteration, requiring no reading of hidden storage. Runs that never activate the challenge can submit a fresh valid pair and ignore the reply. Thus an observable change in that probability breaks oracle swap binding. The number of nodes is polynomial, and summing over the hybrids gives negligible change. Hybrid zero is precisely the procedure of Section 3. This proves (2). $\square$

## 5. A bit experiment at each cut

Fix $i,b$. From a single copy of the state just before the opening challenge, define an experiment $F_{i,b}$. The prover's response circuit for the uniform validity challenge at coordinate $k$ is available reversibly. Use Section 3, with no archive updates, for $t$ iterations at precision $\epsilon$. A fresh question consists of a uniform physical coordinate $k$ and an independent uniform guessed bit $v$. The response circuit receives only $k$. Win exactly if the opening is valid and the specified basis measurement gives $v$. This is a binary projection implemented by a path operation and reversible response computation. Record $k,v$ on wins. Form $y'$ using the first recorded bit per coordinate and fill gaps with zero. Output $f_b(D_b(y'))$.

For any **fixed** archive applied to these circuits, let $a$ be rejection in the corresponding uniform validity test, on the initial state. As $v$ is private the two guessed-bit projections sum to the validity projection, so the initial mean win probability is $(1-a)/2$. At a given iteration the probability of a win on an already recorded coordinate is at most half the expected recorded fraction before that question. On a new coordinate there are at most $M$ wins in the entire run. Monotonicity of coverage and Section 3 give
$$
 \mathbb E[\text{fraction missing from }y']\le a+2\epsilon+2M/t.        \tag{3}
$$
All controlled tests of this experiment are diagonal on the archived physical leaves in their respective measurement bases. This is because at an archived leaf its stored qubit is used only for testing the bit, with the validity checks independent of that stored qubit. The same holds throughout estimation and repair. For its output statistics the archived physical bits can therefore be measured at the outset, and every recorded bit from those slots is exact. On two different cuts we shall compare only the distributions of the output bits to functions of these same classical data. We do not run both experiments on one residual quantum state.

## 6. Accounting for auxiliary tests

Choose a positive dyadic $u$ with inverse polylogarithmic size and
$$
 u\le\min\{1/1024,\tau/100,\kappa\tau/100,\nu,1/(100r)\}.
$$
Take $\epsilon=\delta=u^{12}$, $t=\lceil M/u^{12}\rceil$, and in each use of (2) take $T=\lceil B/u^{12}\rceil$. Suppose for contradiction that the total rejection probability in Section 2 is at most $u^{16}$ on a no instance. Every named test in every fixed basis then has rejection at most $u^{15}$ since its sampling weight is at least $u$.

In each comparison use at most six direct tests, each of weight $1/8$, and at most two additional tests, each of weight $w/8$ with $w=u^8$. Use the remaining weight for unconditional acceptance. A test here can include sampling a question from its specified distribution. One direct test always checks that the dedicated private work registers of the additional experiments are zero, with no opening. In the starting ensemble they are zero. Original prover ancillas for its continuation or opening responses are included in its state, initially as in the real protocol. They need not be zero after extraction. All circuits at a given cut use the very same response register convention for the direct validity and guessed-bit tests. Only fresh internal work of the evaluator, including the records of its repetitions, is counted in the dedicated workspace.

Let $S$ be the sum of the original additional acceptance probabilities, and $S'$ their sum after extraction. If $a'_d$ are direct rejection probabilities, (2) gives
$$
             \sum_d a'_d+w(S-S')\le 6u^{15}+8u^{12}+
                 \operatorname{negl}(\lambda)\le20u^{12}.            \tag{4}
$$
In particular $\sum a'_d\le 3u^8$. Postselect the zero-workspace check, for analysis only. The trace distance from the preceding ensemble, including classical archive labels, is at most $\sqrt{3u^8}\le2u^4$ by purifying and projecting. Thus in this cleaned ensemble

* each direct rejection probability is at most $3u^4$,
* for each direct test the probability of winning with an unarchived protected leaf is at most $8B/T+2u^4\le3u^4$,
* if $S_*$ denotes the sum of additional acceptance probabilities, then $S\le S_*+24u^4$.

An additional test is the coherent implementation of an experiment in Section 5, or its complement. Its controlled checks are genuine path operations, even on dirty workspaces, and its final predicate acts only on outside registers. The cleaned ensemble is used for evaluating its usual zero-initialized behavior. There is only one level of nesting. The outer repetition uses polynomially many calls to circuits of polynomial size including the inner repetitions. Comparisons at different cuts are independent applications of (4).

Here are two consequences for evaluating $S_*$. Call the slots of protected archived physical leaves the shared data. Measure them in the prescribed bases, filling every other physical coordinate arbitrarily to obtain $y$. When needed, a fixed quantum dummy qubit can be used in place of a missing coordinate before measurement.

* With a direct uniform validity test, the expected fraction of protected but unarchived physical coordinates is at most $6u^4$. Indeed a missing coordinate either loses that test or wins with an unarchived leaf. By (3) the expected fraction missing in the experiment is at most $4u^4$. If at most one whole block is unprotected then
$$
 \Pr[d(y',y)>\tau M/3]\le\frac{10u^4}{\tau/3-\tau/8}\le u^3 .        \tag{5}
$$
This uses only the union of the two missing-coordinate sets and the deterministic size bound on the unprotected block.
* Given a direct row test, the probability that $d(y,C_b)>\tau M/3$ is at most $6u^3$. For each fixed far word the probability of a rejecting row avoiding the one possible unprotected block is at least $\kappa\tau/3-\kappa\tau/6\ge u$. A rejecting row avoiding that block implies a direct loss or a win with an unarchived leaf. To justify this implication in probabilities, for each fixed row using only archived slots the augmented acceptance projection is dominated by the parity-pass projection on those slots. Response preparation acts outside them. For a row with a missing slot the sum of the two event probabilities covers the entire mass of that archive. Consequently the classical rejection probability on rows avoiding the unprotected block is at most $6u^4$. This argument charges the probability of hitting the changed block **conditional on a far word**, avoiding an additive per-cut error proportional to the block size.

In particular, except with probability $7u^3$, (5) and the row bound imply that both words give the same logical label. Indeed they are within $\tau M$ of a single codeword.

## 7. Soundness

Let $p_{i,b}$ denote the original probability that $F_{i,b}$ outputs one. This always refers to the ordinary prefix state reached with basis $b$ when no earlier challenge has been made.

**Initial cut.** Protect all initial roots, with direct validity and row tests for each basis, plus the workspace test. Both basis announcements can be computed reversibly from the common pre-announcement state, without access to protected roots. Use additional tests $F_{0,X}$ and $F_{0,Z}$. The cleaned archive yields a single physical state by taking the stored physical qubits and substituting fixed quantum dummy qubits at missing coordinates. Apply the last two bounds of Section 6 separately in each basis. Both estimates refer to this same physical state without any joint measurement of complementary bases. By (1) and the correction channel,
$$
            (p_{0,X}+p_{0,Z})/2\le 3/4+7u^3+12u^4\le 3/4+8u^3.       \tag{6}
$$

**One transition.** For $j=1,\ldots,r$ and fixed $b$, start at cut $j-1$ and protect all physical roots except the one being returned. Use the pre-transition row test and uniform validity at each of the two cuts, plus the workspace test. For the additional tests choose $1-F_{j-1,b}$ and $F_{j,b}$. The latter and the later validity test are conjugated by the same purified transition. This unitary operates entirely outside the protected roots. It may consume the returned root, generate its replacement, and in the last step produce the proximity root. For a direct pre-transition row touching that block, all decodings in the unprotected tree are outside operations and their validity can be included in the projection on outside data. Post-transition validity for the replaced block uses no protected path. Thus every test is of the required form. No test exposes a protected root to the prover.

The shared coordinates have identical measurement bases on both sides and their archive is untouched by the transition. The transition may have arbitrary correlations with that archive. For each of the two marginal experiments compare its output to $f_b(D_b(y))$ on the common measured data, using the pre-transition row test. The far event costs at most $6u^3$ for each marginal and (5) costs at most $u^3$. Hence $S_*\le1+14u^3$. It follows that
$$
             p_{j,b}-p_{j-1,b}\le14u^3+24u^4\le15u^3.               \tag{7}
$$

**Last cut.** For each basis protect all report roots and the proximity root. Use direct uniform report validity, proximity and workspace tests. Use the single additional test $1-F_{r,b}$. Complete the measured archive to a report $y$ and a proof string by arbitrary filling. For a classical proximity query whose slots are all archived, the augmented acceptance projection is dominated by the classical pass projection on the queried bits. A query using a missing slot is covered by the loss and uncovered-win events just as for the row test. Thus the expected rejection of the classical proximity verifier on these strings is at most $6u^4$. Since $\nu\ge u$, the probability $d(y,A_b)>\tau M/3$ is at most $6u^3$. By (5), with probability at least $1-7u^3$ the experiment's word decodes to the logical label of a member of $A_b$. Therefore
$$
                  p_{r,b}\ge1-7u^3-24u^4\ge1-8u^3.                 \tag{8}
$$

Averaging (7) over bases and summing over transitions, (6) and (8) imply $1/4\le(16+15r)u^3$, contrary to the choice of $u$. All negligible terms can be taken uniformly over the polynomially many comparisons because any nonnegligible exceptional choice of parameters, cut, basis or node on a subsequence can be hardwired as polynomial advice. The contradiction proves rejection greater than $u^{16}$ for all sufficiently large security parameters.

Finally perform $\lceil\lambda/u^{16}\rceil$ sequential independent repetitions with fresh honest witnesses and accept only if all tests pass. Conditional on any earlier successful prefix of positive probability the residual prover state is permitted auxiliary quantum input to the one-run bound. Uniformity follows by hardwiring a violating round and using that state as advice. Thus the success probability on no instances is at most $\exp(-\lambda)$ up to negligible implementation error. The repetition factor preserves both resource bounds. This concludes the proof.
