using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.NPCs
{
    public class Troll : ModNPC
    {
        public override void SetStaticDefaults()
        {
            Main.npcFrameCount[Type] = 3;
        }

        public override void SetDefaults()
        {
            NPC.width = 44;
            NPC.height = 58;
            NPC.damage = 42;
            NPC.defense = 14;
            NPC.lifeMax = 220;
            NPC.HitSound = new SoundStyle("Asgard/Sounds/troll_hit", 3) { Volume = 0.8f, MaxInstances = 5 };
            NPC.DeathSound = new SoundStyle("Asgard/Sounds/troll_death", 2) { Volume = 0.9f, MaxInstances = 4 };
            NPC.knockBackResist = 0.1f;
            NPC.value = 400.0f;
            NPC.aiStyle = NPCAIStyleID.Fighter;
            AIType = NPCID.Zombie;
            AnimationType = NPCID.Zombie;
        }

        public override float SpawnChance(NPCSpawnInfo spawnInfo)
        {
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.HelsHollowArea))
            {
                return 0.3f;
            }
            return (spawnInfo.Player.ZoneDirtLayerHeight || spawnInfo.Player.ZoneRockLayerHeight) ? 0.05f : 0f;
        }

        public override void ModifyNPCLoot(NPCLoot npcLoot)
        {
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.TrollHide>(), 2, 1, 3));
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.RuneStone>(), 3, 1, 3));
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.ThunderIron>(), 12, 1, 1));
        }
    }
}
