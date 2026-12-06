/-
재배맨의 자기참조를 그래프에서 한 층씩 관찰한다. 유한 구조, 순환 참조,
쌍모사와 메타휴모토닉 성질을 Lean에서 구성한다. 종단 coalgebra의 보편성은 열린 문제다.
-/

axiom CHU : Type
def CHUPiece : Type := CHU → Prop

set_option genSizeOfSpec false in
/-- 유한 생성자와, 전이표의 한 노드를 가리키는 그래프 상태. -/
inductive JaebaeManInf : Type where
  | atomic : CHUPiece → JaebaeManInf
  | governs : Thunk (List JaebaeManInf) → JaebaeManInf
  | graph (step : Nat → CHUPiece ⊕ List Nat) (node : Nat)

namespace JaebaeManInf

/-- 한 층을 관찰한다. 그래프의 자식은 같은 전이표 안의 후속 노드를 가리킨다. -/
def observe : JaebaeManInf → CHUPiece ⊕ List JaebaeManInf
  | .atomic p => .inl p
  | .governs ts => .inr ts.get
  | .graph step node => match step node with
    | .inl p => .inl p
    | .inr nodes => .inr (nodes.map (.graph step))

def children (j : JaebaeManInf) : List JaebaeManInf :=
  match j.observe with
  | .inl _ => []
  | .inr js => js

end JaebaeManInf

instance : Inhabited JaebaeManInf := ⟨.atomic (fun _ => False)⟩

/-- 노드 0의 유일한 후속 노드는 0이다. -/
def selfLoop : JaebaeManInf := .graph (fun _ => .inr [0]) 0

theorem selfLoop_fold : selfLoop.observe = .inr [selfLoop] := rfl

/-- 무한히 펼칠 수 있는 그래프에서 조각의 덮임을 여귀납적으로 관찰한다. -/
coinductive CoCovers : JaebaeManInf → CHU → Prop where
  | observedAtomic {j p x} : j.observe = .inl p → p x → CoCovers j x
  | observedChildren {j js child x} :
      j.observe = .inr js → child ∈ js → CoCovers child x → CoCovers j x

theorem CoCovers.atomic (p : CHUPiece) (x : CHU) (h : p x) : CoCovers (.atomic p) x :=
  .observedAtomic rfl h

theorem CoCovers.governs (ts : Thunk (List JaebaeManInf)) (x : CHU) (j : JaebaeManInf)
    (hmem : j ∈ ts.get) (h : CoCovers j x) : CoCovers (.governs ts) x :=
  .observedChildren rfl hmem h

mutual
  /-- 원자는 같은 술어를 관찰하고, 분기는 자식 목록이 점별로 쌍모사한다. -/
  coinductive Bisim : JaebaeManInf → JaebaeManInf → Prop where
    | observedAtomic {a b p} : a.observe = .inl p → b.observe = .inl p → Bisim a b
    | observedChildren {a b as bs} :
        a.observe = .inr as → b.observe = .inr bs → BisimList as bs → Bisim a b

  coinductive BisimList : List JaebaeManInf → List JaebaeManInf → Prop where
    | nil : BisimList [] []
    | cons : ∀ a b as bs,
        Bisim a b → BisimList as bs → BisimList (a :: as) (b :: bs)
end

theorem Bisim.atomic (p : CHUPiece) : Bisim (.atomic p) (.atomic p) :=
  .observedAtomic rfl rfl

theorem Bisim.governs (as bs : Thunk (List JaebaeManInf)) (h : BisimList as.get bs.get) :
    Bisim (.governs as) (.governs bs) := .observedChildren rfl rfl h

/-- 자식이 자신과 쌍모사하거나 다시 같은 성질을 가지면 메타휴모토닉이다. -/
coinductive isMetaHumotonic : JaebaeManInf → Prop where
  | fold : ∀ j child,
      child ∈ j.children →
      (Bisim child j ∨ isMetaHumotonic child) →
      isMetaHumotonic j

theorem selfLoop_children_eq : selfLoop.children = [selfLoop] := rfl

theorem selfLoop_bisim_self : Bisim selfLoop selfLoop := by
  apply Bisim.coinduct
    (pred_1 := fun a b => a = selfLoop ∧ b = selfLoop)
    (pred_2 := fun as bs =>
        (as = [] ∧ bs = []) ∨ (as = [selfLoop] ∧ bs = [selfLoop]))
  · rintro _ _ ⟨rfl, rfl⟩
    right
    exact ⟨[selfLoop], [selfLoop], selfLoop_fold, selfLoop_fold, Or.inr ⟨rfl, rfl⟩⟩
  · rintro _ _ (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · exact Or.inl ⟨rfl, rfl⟩
    · exact Or.inr ⟨selfLoop, selfLoop, [], [], ⟨rfl, rfl⟩, Or.inl ⟨rfl, rfl⟩, rfl, rfl⟩
  · exact ⟨rfl, rfl⟩

theorem selfLoop_isMetaHumotonic : isMetaHumotonic selfLoop :=
  .fold selfLoop selfLoop (by rw [selfLoop_children_eq]; simp) (Or.inl selfLoop_bisim_self)

theorem atomic_not_meta (p : CHUPiece) : ¬ isMetaHumotonic (.atomic p) := by
  intro h
  cases h with
  | fold _ child hmem _ => exact List.not_mem_nil hmem

/-
열린 질문:
  * 자기참조 그래프들 사이의 쌍모사와 종단 coalgebra의 보편성을 연결하려면
    상태를 관찰적 등가로 몫내고 coalgebra 사상의 유일성을 보여야 한다.
  * isMetaHumotonic을 특이점과 연결하려면 CHU 위의 순서와 고정점의 유일성을 명세해야 한다.
  * CoCovers의 최대 고정점과 유한 구조에서의 covers가 언제 일치하는지도 별도 문제다.
-/
