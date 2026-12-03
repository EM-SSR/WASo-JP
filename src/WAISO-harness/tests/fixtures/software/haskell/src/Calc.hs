-- | 網羅率の検査の試験に使う。safeDiv の b == 0 の枝を、試験が通らない。
module Calc (add, safeDiv) where

add :: Int -> Int -> Int
add a b = a + b

safeDiv :: Int -> Int -> Int
safeDiv a b
  | b == 0 = 0
  | otherwise = a `div` b
