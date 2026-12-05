using System;
using System.Collections.Generic;
using Terraria;
using Terraria.GameContent.Generation;
using Terraria.ID;
using Terraria.IO;
using Terraria.ModLoader;
using Terraria.WorldBuilding;

namespace Asgard.Systems
{
    /// <summary>Remakes the snow biome after the vanilla "Generate Ice Biome" pass: finds the widest snowy stretch (or picks a spot), pushes it outwards over forest ground
    /// only, turns the ground of the whole biome into snow over ice down to a deep floor, drifts the surface, raises ice spires, freezes lakes (a thin ice sheet over water),
    /// threads ice veins and cuts frost caves. The structures with "site": "snow" and "region": "ice" are placed on the result.</summary>
    public class IceGenSystem : ModSystem
    {
        private const int Extra = 130;
        private const int Depth = 90;
        private const int Spires = 28;
        private const int Lakes = 4;
        private const int Veins = 50;
        private const int Caves = 12;
        public static int NewL;
        public static int NewR;

        public override void ModifyWorldGenTasks(List<GenPass> tasks, ref double totalWeight)
        {
            int index = tasks.FindIndex(pass => pass.Name.Equals("Generate Ice Biome"));
            if (index == -1)
            {
                index = tasks.FindIndex(pass => pass.Name.Equals("Pyramids")) - 1;
            }
            if (index < 0)
            {
                index = tasks.Count - 2;
            }
            tasks.Insert(index + 1, new PassLegacy("AsgardFrost", GenerateIce));
        }

        /// <summary>True for a solid tile that belongs to a floating island: below its solid run there is open sky for 30 tiles.</summary>
        private static bool Floating(int x, int y)
        {
            int yy = y;
            while (yy < Main.maxTilesY - 1 && Main.tile[x, yy].HasTile && Main.tileSolid[Main.tile[x, yy].TileType])
            {
                yy++;
            }
            for (int k = 0; k < 30 && yy + k < Main.maxTilesY - 1; k++)
            {
                if (Main.tile[x, yy + k].HasTile && Main.tileSolid[Main.tile[x, yy + k].TileType])
                {
                    return false;
                }
            }
            return true;
        }

        private static int SurfaceY(int x)
        {
            for (int y = 60; y < (int)Main.worldSurface; y++)
            {
                Tile tile = Main.tile[x, y];
                if (tile.HasTile && Main.tileSolid[tile.TileType] && !Floating(x, y))
                {
                    return y;
                }
            }
            return -1;
        }

        private static bool IsSnowy(int t)
        {
            return t == TileID.SnowBlock || t == TileID.IceBlock || t == TileID.Slush;
        }

        private static bool Native(int t)
        {
            return t == TileID.Grass || t == TileID.Dirt || t == TileID.Stone || t == TileID.ClayBlock || IsSnowy(t);
        }

        private static bool Convertible(int t)
        {
            return t == TileID.Grass || t == TileID.Dirt || t == TileID.Stone || t == TileID.ClayBlock;
        }

        private static void GenerateIce(GenerationProgress progress, GameConfiguration configuration)
        {
            progress.Message = "Freezing the realm of Jotunheim";
            int lo = 300;
            int hi = Main.maxTilesX - 300;
            int bestL = -1;
            int bestR = -1;
            int runL = -1;
            int runR = -1;
            int gap = 0;
            for (int x = lo; x <= hi; x++)
            {
                int sy = SurfaceY(x);
                bool snowy = sy > 0 && IsSnowy(Main.tile[x, sy].TileType);
                if (snowy)
                {
                    if (runL < 0)
                    {
                        runL = x;
                    }
                    runR = x;
                    gap = 0;
                }
                else if (runL >= 0)
                {
                    gap++;
                    if (gap > 12)
                    {
                        if (runR - runL > bestR - bestL)
                        {
                            bestL = runL;
                            bestR = runR;
                        }
                        runL = -1;
                    }
                }
            }
            if (runL >= 0 && runR - runL > bestR - bestL)
            {
                bestL = runL;
                bestR = runR;
            }
            if (bestR - bestL < 60)
            {
                int c = WorldGen.genRand.Next(Main.maxTilesX / 5, Main.maxTilesX * 4 / 5);
                bestL = c;
                bestR = c;
            }
            int newL = bestL;
            for (int x = bestL - 1; x >= bestL - Extra && x > lo; x--)
            {
                int sy = SurfaceY(x);
                if (sy < 0 || !Native(Main.tile[x, sy].TileType))
                {
                    break;
                }
                newL = x;
            }
            int newR = bestR;
            for (int x = bestR + 1; x <= bestR + Extra && x < hi; x++)
            {
                int sy = SurfaceY(x);
                if (sy < 0 || !Native(Main.tile[x, sy].TileType))
                {
                    break;
                }
                newR = x;
            }
            int converted = 0;
            for (int x = newL; x <= newR; x++)
            {
                int sy = SurfaceY(x);
                if (sy < 0)
                {
                    continue;
                }
                double amp = Math.Min(1.0, Math.Min(x - newL, newR - x) / 28.0);
                if (x >= bestL && x <= bestR)
                {
                    amp *= 0.6;
                }
                ConvertColumn(x, sy, amp);
                converted++;
            }
            for (int i = 0; i < Spires; i++)
            {
                RaiseSpire(WorldGen.genRand.Next(newL + 10, newR - 10));
            }
            for (int i = 0; i < Lakes; i++)
            {
                FreezeLake(WorldGen.genRand.Next(newL + 24, newR - 24));
            }
            for (int i = 0; i < Veins; i++)
            {
                int vx = WorldGen.genRand.Next(newL, newR);
                int vsy = SurfaceY(vx);
                if (vsy > 0)
                {
                    WorldGen.TileRunner(vx, vsy + WorldGen.genRand.Next(20, Depth - 8), WorldGen.genRand.Next(3, 7), WorldGen.genRand.Next(10, 22), i % 3 == 0 ? TileID.BreakableIce : TileID.IceBlock);
                }
            }
            for (int i = 0; i < Caves; i++)
            {
                int cx = WorldGen.genRand.Next(newL, newR);
                int csy = SurfaceY(cx);
                if (csy > 0)
                {
                    WorldGen.TileRunner(cx, csy + WorldGen.genRand.Next(26, Depth - 12), WorldGen.genRand.Next(6, 12), WorldGen.genRand.Next(40, 90), -1, false, WorldGen.genRand.Next(-3, 4), WorldGen.genRand.Next(-1, 2));
                }
            }
            NewL = newL;
            NewR = newR;
            ModContent.GetInstance<AsgardMod>().Logger.Info("ICE old=" + bestL + ".." + bestR + " new=" + newL + ".." + newR + " columns=" + converted);
        }

        private static void ConvertColumn(int x, int sy, double amp)
        {
            for (int y = Math.Max(10, sy - 45); y < sy; y++)
            {
                Tile above = Main.tile[x, y];
                if (above.HasTile && !Main.tileSolid[above.TileType])
                {
                    above.ClearEverything();
                }
            }
            int depth = Depth + (int)(8.0 * Math.Sin(x * 0.07));
            for (int y = sy; y < sy + depth && y < Main.maxTilesY - 250; y++)
            {
                Tile t = Main.tile[x, y];
                if (!t.HasTile || !Convertible(t.TileType))
                {
                    continue;
                }
                int k = y - sy;
                int h = ((x * 7) + (y * 13)) % 5;
                t.TileType = (ushort)(k < 10 ? TileID.SnowBlock : (k < 34 ? (h == 0 ? TileID.IceBlock : TileID.SnowBlock) : TileID.IceBlock));
                if (k >= 8 && t.WallType == WallID.Dirt)
                {
                    t.WallType = (ushort)(k < 34 ? WallID.SnowWallUnsafe : WallID.IceUnsafe);
                }
            }
            int drift = (int)(amp * (2.5 + 3.0 * Math.Sin(x * 0.06) + 2.0 * Math.Sin(x * 0.17 + 0.7)));
            for (int y = sy - drift; y < sy; y++)
            {
                if (!Main.tile[x, y].HasTile)
                {
                    WorldGen.PlaceTile(x, y, TileID.SnowBlock, true, true);
                }
            }
            for (int y = sy - drift - 1; y < sy + 40; y++)
            {
                WorldGen.SquareTileFrame(x, y, true);
            }
        }

        private static void RaiseSpire(int cx)
        {
            int h = WorldGen.genRand.Next(14, 32);
            int w = WorldGen.genRand.Next(3, 6);
            for (int k = 0; k < h; k++)
            {
                int half = Math.Max(0, (int)(w * (1.0 - (double)k / h)));
                for (int dx = -half; dx <= half; dx++)
                {
                    int x = cx + dx;
                    int sy = SurfaceY(x);
                    if (sy < 0)
                    {
                        continue;
                    }
                    int y = sy - 1 - k;
                    if (k == 0)
                    {
                        y = sy - 1;
                    }
                    if (!Main.tile[x, y].HasTile)
                    {
                        WorldGen.PlaceTile(x, y, k < 3 ? TileID.SnowBlock : TileID.IceBlock, true, true);
                    }
                }
            }
        }

        private static void FreezeLake(int cx)
        {
            int w = 26;
            int baseY = SurfaceY(cx);
            if (baseY < 0)
            {
                return;
            }
            for (int dx = -w / 2; dx <= w / 2; dx++)
            {
                int x = cx + dx;
                double u = (double)dx / (w / 2.0);
                int d = (int)(5.0 * (1.0 - u * u));
                for (int y = baseY - 6; y <= baseY + d; y++)
                {
                    Tile t = Main.tile[x, y];
                    if (y >= baseY && y <= baseY + d)
                    {
                        if (t.HasTile)
                        {
                            t.ClearEverything();
                        }
                        if (y > baseY)
                        {
                            t.LiquidAmount = 255;
                            t.LiquidType = LiquidID.Water;
                        }
                    }
                    else if (t.HasTile && !Main.tileSolid[t.TileType])
                    {
                        t.ClearEverything();
                    }
                }
                WorldGen.PlaceTile(x, baseY, TileID.IceBlock, true, true);
                if (!Main.tile[x, baseY + d + 1].HasTile)
                {
                    WorldGen.PlaceTile(x, baseY + d + 1, TileID.IceBlock, true, true);
                }
            }
        }
    }
}
