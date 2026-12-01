module FSharpMainSets

open System

let unionSets (a: Set<'T>) (b: Set<'T>) : Set<'T> =
    Set.union a b

let intersectSets (a: Set<'T>) (b: Set<'T>) : Set<'T> =
    Set.intersect a b

let differenceSets (a: Set<'T>) (b: Set<'T>) : Set<'T> =
    Set.difference a b

[<EntryPoint>]
let main argv =
    let s1 = Set.ofList [ 1; 2; 3; 4 ]
    let s2 = Set.ofList [ 3; 4; 5; 6 ]

    printfn "Set A: %A" (Set.toList s1)
    printfn "Set B: %A" (Set.toList s2)
    printfn "Union: %A" (Set.toList (unionSets s1 s2))
    printfn "Intersection: %A" (Set.toList (intersectSets s1 s2))
    printfn "Difference (A - B): %A" (Set.toList (differenceSets s1 s2))
    0
