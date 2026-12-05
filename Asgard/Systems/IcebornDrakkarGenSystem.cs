using System;
using System.Collections.Generic;
using Microsoft.Xna.Framework;
using Terraria;
using Terraria.GameContent.Generation;
using Terraria.ID;
using Terraria.IO;
using Terraria.ModLoader;
using Terraria.WorldBuilding;

namespace Asgard.Systems
{
    /// <summary>Adds IcebornDrakkar to world generation (site: snow) and stocks its chests by role. The layout is IcebornDrakkarBlueprint.</summary>
    public class IcebornDrakkarGenSystem : ModSystem
    {
        private static readonly int[][] ChestCells = new int[][]
        {
            new int[] { 17, 21 },
            new int[] { 41, 21 },
            new int[] { 33, 21 },
        };

        private static readonly string[] ChestRoles = new string[] { "hold", "hold", "hold" };

        public override void ModifyWorldGenTasks(List<GenPass> tasks, ref double totalWeight)
        {
            int index = tasks.FindIndex(pass => pass.Name.Equals("Pyramids"));
            if (index == -1)
            {
                index = tasks.Count - 1;
            }
            tasks.Insert(index + 1, new PassLegacy("IcebornDrakkar", GenerateIcebornDrakkar));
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

        private static bool IsSand(int type)
        {
            return type == TileID.Sand || type == TileID.HardenedSand || type == TileID.Sandstone;
        }

        private static bool IsSnow(int type)
        {
            return type == TileID.SnowBlock || type == TileID.IceBlock || type == TileID.Slush;
        }

        private static void Put(Chest chest, ref int slot, int type, int stack)
        {
            if (slot < 40)
            {
                chest.item[slot].SetDefaults(type);
                chest.item[slot].stack = stack;
                slot++;
            }
        }

        private static void GenerateIcebornDrakkar(GenerationProgress progress, GameConfiguration configuration)
        {
            progress.Message = "Building IcebornDrakkar";
            int W = IcebornDrakkarBlueprint.Width;
            int H = IcebornDrakkarBlueprint.Height;
            int groundRow = IcebornDrakkarBlueprint.GroundRow;
            int bestX = -1;
            double bestScore = -1000.0;
            for (int attempt = 0; attempt < 400; attempt++)
            {
                int x0 = WorldGen.genRand.Next(Main.maxTilesX / 8, Main.maxTilesX * 7 / 8 - W);
                if (Systems.AsgardWorld.FrostGiantHallArea.Width > 0 && x0 < Systems.AsgardWorld.FrostGiantHallArea.X + Systems.AsgardWorld.FrostGiantHallArea.Width + 12 && x0 + W + 12 > Systems.AsgardWorld.FrostGiantHallArea.X)
                {
                    continue;
                }
                if (Systems.AsgardWorld.JotunWatchtowerArea.Width > 0 && x0 < Systems.AsgardWorld.JotunWatchtowerArea.X + Systems.AsgardWorld.JotunWatchtowerArea.Width + 12 && x0 + W + 12 > Systems.AsgardWorld.JotunWatchtowerArea.X)
                {
                    continue;
                }
                int sand = 0;
                int snow = 0;
                int ground = 0;
                int count = 0;
                int minY = int.MaxValue;
                int maxY = 0;
                for (int x = x0; x < x0 + W; x += 3)
                {
                    int y = SurfaceY(x);
                    if (y < 0)
                    {
                        continue;
                    }
                    count++;
                    minY = Math.Min(minY, y);
                    maxY = Math.Max(maxY, y);
                    int t = Main.tile[x, y].TileType;
                    if (IsSand(t))
                    {
                        sand++;
                    }
                    else if (IsSnow(t))
                    {
                        snow++;
                    }
                    else if (t == TileID.Grass || t == TileID.Dirt || t == TileID.Stone)
                    {
                        ground++;
                    }
                }
                if (count == 0)
                {
                    continue;
                }
                double score = snow / (double)count * 100.0 - (maxY - minY) * 2.0;
                if (score > bestScore)
                {
                    bestScore = score;
                    bestX = x0;
                }
            }
            if (bestX < 0)
            {
                return;
            }
            List<int> ys = new List<int>();
            for (int x = bestX; x < bestX + W; x += 2)
            {
                int y = SurfaceY(x);
                if (y > 0)
                {
                    ys.Add(y);
                }
            }
            ys.Sort();
            int groundLine = ys[ys.Count / 2];
            int top = groundLine - groundRow;
            for (int x = bestX; x < bestX + W; x++)
            {
                for (int y = top - 2; y < groundLine; y++)
                {
                    Main.tile[x, y].ClearEverything();
                }
                for (int y = groundLine; y < groundLine + 3; y++)
                {
                    WorldGen.PlaceTile(x, y, TileID.SnowBlock, true, true);
                }
            }
            Dictionary<char, int> tiles = new Dictionary<char, int>();
            tiles['B'] = ModContent.TileType<Tiles.RimestoneTile>();
            tiles['G'] = ModContent.TileType<Tiles.ValhallaGoldTile>();
            tiles['H'] = ModContent.TileType<Tiles.FrostBrickTile>();
            tiles['L'] = ModContent.TileType<Tiles.FrostBrickTile>();
            for (int r = 0; r < H; r++)
            {
                progress.Set(r / (float)H);
                string row = IcebornDrakkarBlueprint.Decode(r);
                for (int c = 0; c < W; c++)
                {
                    char ch = row[c];
                    int x = bestX + c;
                    int y = top + r;
                    if (ch == ' ')
                    {
                        continue;
                    }
                    Tile tile = Main.tile[x, y];
                    tile.ClearEverything();
                    if (ch == '.' || ch == 'c' || ch == 'C' || ch == 'T' || ch == 'p' || ch == 'K' || ch == 'R')
                    {
                        tile.WallType = WallID.StoneSlab;
                    }
                    else if (ch == 'w')
                    {
                        tile.WallType = WallID.StoneSlab;
                    }
                    else
                    {
                        WorldGen.PlaceTile(x, y, tiles[ch], true, true);
                    }
                }
            }
            for (int r = 0; r < H; r++)
            {
                string row = IcebornDrakkarBlueprint.Decode(r);
                for (int c = 0; c < W; c++)
                {
                    int x = bestX + c;
                    int y = top + r;
                    switch (row[c])
                    {
                        case 'p':
                            WorldGen.PlaceTile(x, y, TileID.Platforms, true, true, -1, 0);
                            break;
                        case 'K':
                            WorldGen.PlaceTile(x, y, TileID.Spikes, true, true);
                            break;
                        case 'T':
                            WorldGen.PlaceTile(x, y, TileID.Torches, true, false, -1, 0);
                            break;
                    }
                }
            }
            int chestsPlaced = 0;
            for (int i = 0; i < ChestCells.Length; i++)
            {
                int cx = bestX + ChestCells[i][0];
                int cy = top + ChestCells[i][1] + 1;   // ChestCells holds the chest's top-left; WorldGen.PlaceChest wants its bottom-left (the tile object's origin), so every chest was rejected (the PLACED log showed chests=0/N)
                int index = WorldGen.PlaceChest(cx, cy, (ushort)TileID.Containers, false, 1);
                if (index < 0)
                {
                    continue;
                }
                chestsPlaced++;
                Chest chest = Main.chest[index];
                int slot = 0;
                switch (ChestRoles[i])
                {
                case "hold":
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.FrostGiantTear>(), WorldGen.genRand.Next(1, 4)); }
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ItemID.GoldCoin, WorldGen.genRand.Next(2, 7)); }
                    if (WorldGen.genRand.Next(4) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.DraugrBlade>(), WorldGen.genRand.Next(1, 2)); }
                    break;
                }
            }
            ModContent.GetInstance<AsgardMod>().Logger.Info("PLACED IcebornDrakkar x=" + bestX + " y=" + top + " w=" + W + " h=" + H + " chests=" + chestsPlaced + "/" + ChestCells.Length);
            Systems.AsgardWorld.IcebornDrakkarArea = new Rectangle(bestX, top, W, H);
        }
    }
}
