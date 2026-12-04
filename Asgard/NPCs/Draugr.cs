using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.NPCs
{
    public class Draugr : ModNPC
    {
        public override void SetStaticDefaults()
        {
            Main.npcFrameCount[Type] = 3;
        }

        public override void SetDefaults()
        {
            NPC.width = 40;
            NPC.height = 56;
            NPC.damage = 28;
            NPC.defense = 10;
            NPC.lifeMax = 85;
            NPC.HitSound = new SoundStyle("Asgard/Sounds/draugr_hit", 3) { Volume = 0.8f, MaxInstances = 5 };
            NPC.DeathSound = new SoundStyle("Asgard/Sounds/draugr_death", 2) { Volume = 0.9f, MaxInstances = 4 };
            NPC.knockBackResist = 0.4f;
            NPC.value = 120.0f;
            NPC.aiStyle = NPCAIStyleID.Fighter;
            AIType = NPCID.Zombie;
            AnimationType = NPCID.Zombie;
        }

        public override float SpawnChance(NPCSpawnInfo spawnInfo)
        {
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.ValhallaHallArea))
            {
                return 0.5f;
            }
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.HelsHollowArea))
            {
                return 0.4f;
            }
            return spawnInfo.Player.ZoneOverworldHeight ? 0.07f : 0f;
        }

        public override void ModifyNPCLoot(NPCLoot npcLoot)
        {
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.RuneStone>(), 4, 1, 2));
            npcLoot.Add(ItemDropRule.Common(ItemID.Bone, 1, 1, 3));
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.DraugrBlade>(), 25, 1, 1));
            npcLoot.Add(ItemDropRule.Common(ItemID.IronBar, 8, 1, 1));
        }
    }
}
