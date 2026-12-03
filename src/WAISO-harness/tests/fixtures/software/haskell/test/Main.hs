module Main (main) where

import Calc (add, safeDiv)
import System.Exit (exitFailure, exitSuccess)

main :: IO ()
main = if add 2 3 == 5 && safeDiv 6 3 == 2 then exitSuccess else exitFailure
