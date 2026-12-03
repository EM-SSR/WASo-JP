-- | 証明の検査の試験に使う。decr は 0 より大きいという篩型を満たさないので、LiquidHaskell の検査に失敗する。
module Bounded (incr, decr) where

{-@ incr :: x:Nat -> {v:Nat | v > x} @-}
incr :: Int -> Int
incr x = x + 1

{-@ decr :: x:Nat -> {v:Nat | v > 0} @-}
decr :: Int -> Int
decr x = x - 1
