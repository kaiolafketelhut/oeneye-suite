module Tests

open System
open Xunit
open FSharpMainSets

[<Fact>]
let ``Test unionSets`` () =
    let a = Set.ofList [1; 2]
    let b = Set.ofList [2; 3]
    let result = unionSets a b
    Assert.True([1; 2; 3] = Set.toList result)

[<Fact>]
let ``Test intersectSets`` () =
    let a = Set.ofList [1; 2; 3]
    let b = Set.ofList [2; 3; 4]
    let result = intersectSets a b
    Assert.True([2; 3] = Set.toList result)

[<Fact>]
let ``Test differenceSets`` () =
    let a = Set.ofList [1; 2; 3]
    let b = Set.ofList [2; 3; 4]
    let result = differenceSets a b
    Assert.True([1] = Set.toList result)
