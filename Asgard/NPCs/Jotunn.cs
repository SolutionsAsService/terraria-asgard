using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.NPCs
{
    public class Jotunn : ModNPC
    {
        public override void SetStaticDefaults()
        {
            Main.npcFrameCount[Type] = 3;
        }

        public override void SetDefaults()
        {
            NPC.width = 48;
            NPC.height = 68;
            NPC.damage = 52;
            NPC.defense = 18;
            NPC.lifeMax = 340;
            NPC.HitSound = new SoundStyle("Asgard/Sounds/jotunn_hit", 3) { Volume = 0.8f, MaxInstances = 5 };
            NPC.DeathSound = new SoundStyle("Asgard/Sounds/jotunn_death", 2) { Volume = 0.9f, MaxInstances = 4 };
            NPC.knockBackResist = 0.05f;
            NPC.value = 900.0f;
            NPC.aiStyle = NPCAIStyleID.Fighter;
            AIType = NPCID.Zombie;
            AnimationType = NPCID.Zombie;
        }

        public override float SpawnChance(NPCSpawnInfo spawnInfo)
        {
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.HelsHollowArea))
            {
                return 0.2f;
            }
            return (spawnInfo.Player.ZoneDirtLayerHeight || spawnInfo.Player.ZoneRockLayerHeight) ? 0.03f : 0f;
        }

        public override void ModifyNPCLoot(NPCLoot npcLoot)
        {
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.FrostGiantTear>(), 2, 1, 2));
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.RainbowShard>(), 14, 1, 1));
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.Heartwood>(), 6, 1, 2));
        }
    }
}
