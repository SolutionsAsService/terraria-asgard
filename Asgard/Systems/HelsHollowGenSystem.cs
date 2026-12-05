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
    /// <summary>Adds HelsHollow to world generation (site: underground) and stocks its chests by role. The layout is HelsHollowBlueprint.</summary>
    public class HelsHollowGenSystem : ModSystem
    {
        private static readonly int[][] ChestCells = new int[][]
        {
            new int[] { 27, 28 },
            new int[] { 12, 23 },
            new int[] { 17, 8 },
            new int[] { 52, 23 },
            new int[] { 7, 13 },
            new int[] { 57, 3 },
            new int[] { 42, 13 },
            new int[] { 32, 3 },
        };

        private static readonly string[] ChestRoles = new string[] { "great", "dead_end", "dead_end", "dead_end", "dead_end", "dead_end", "dead_end", "dead_end" };

        public override void ModifyWorldGenTasks(List<GenPass> tasks, ref double totalWeight)
        {
            int index = tasks.FindIndex(pass => pass.Name.Equals("Pyramids"));
            if (index == -1)
            {
                index = tasks.Count - 1;
            }
            tasks.Insert(index + 1, new PassLegacy("HelsHollow", GenerateHelsHollow));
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

        private static void GenerateHelsHollow(GenerationProgress progress, GameConfiguration configuration)
        {
            progress.Message = "Building HelsHollow";
            int W = HelsHollowBlueprint.Width;
            int H = HelsHollowBlueprint.Height;
            int groundRow = HelsHollowBlueprint.GroundRow;
            int x0 = WorldGen.genRand.Next(Main.maxTilesX / 6, Main.maxTilesX * 5 / 6 - W);
            int y0 = (int)Main.rockLayer + 40 + WorldGen.genRand.Next(0, 120);
            for (int tries = 0; tries < 40; tries++)
            {
                bool clash = false;
                Rectangle mine = new Rectangle(x0 - 14, y0 - 14, W + 28, H + 28);
                if (Systems.AsgardWorld.GiantsBarrowArea.Width > 0 && mine.Intersects(Systems.AsgardWorld.GiantsBarrowArea))
                {
                    clash = true;
                }
                if (!clash)
                {
                    break;
                }
                x0 = WorldGen.genRand.Next(Main.maxTilesX / 6, Main.maxTilesX * 5 / 6 - W);
                y0 = (int)Main.rockLayer + 40 + WorldGen.genRand.Next(0, 120);
            }
            if (y0 + H > Main.maxTilesY - 260)
            {
                y0 = Main.maxTilesY - 260 - H;
            }
            int bestX = x0;
            int top = y0;
            for (int y = top - 1; y < top + H + 1; y++)
            {
                for (int x = bestX - 1; x < bestX + W + 1; x++)
                {
                    Main.tile[x, y].ClearEverything();
                }
            }
            Dictionary<char, int> tiles = new Dictionary<char, int>();
            tiles['B'] = ModContent.TileType<Tiles.HelStoneTile>();
            tiles['G'] = ModContent.TileType<Tiles.HelStoneTile>();
            tiles['H'] = ModContent.TileType<Tiles.CarvedRuneTile>();
            tiles['L'] = ModContent.TileType<Tiles.RuneMossTile>();
            for (int r = 0; r < H; r++)
            {
                progress.Set(r / (float)H);
                string row = HelsHollowBlueprint.Decode(r);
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
                string row = HelsHollowBlueprint.Decode(r);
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
                case "great":
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.Gjallarhorn>(), WorldGen.genRand.Next(1, 2)); }
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.FenrirsChain>(), WorldGen.genRand.Next(1, 2)); }
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.OdinsMantle>(), WorldGen.genRand.Next(1, 2)); }
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ItemID.GoldCoin, WorldGen.genRand.Next(15, 31)); }
                    break;
                case "dead_end":
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.RuneStone>(), WorldGen.genRand.Next(2, 7)); }
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.SerpentScale>(), WorldGen.genRand.Next(1, 4)); }
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ModContent.ItemType<Items.FreyrsTotem>(), WorldGen.genRand.Next(1, 2)); }
                    if (WorldGen.genRand.Next(1) == 0) { Put(chest, ref slot, ItemID.GoldCoin, WorldGen.genRand.Next(2, 9)); }
                    break;
                }
            }
            ModContent.GetInstance<AsgardMod>().Logger.Info("PLACED HelsHollow x=" + bestX + " y=" + top + " w=" + W + " h=" + H + " chests=" + chestsPlaced + "/" + ChestCells.Length);
            // a three-wide shaft with a rope from the entrance up to the surface
            int sx = bestX + 2;
            int surfaceY = SurfaceY(sx + 1);
            for (int y = top + 1; y >= Math.Max(surfaceY - 2, 60); y--)
            {
                for (int dx = 0; dx < 3; dx++)
                {
                    Main.tile[sx + dx, y].ClearEverything();
                }
                WorldGen.PlaceTile(sx + 1, y, TileID.Rope, true, true);
            }
            Systems.AsgardWorld.HelsHollowArea = new Rectangle(bestX, top, W, H);
        }
    }
}
