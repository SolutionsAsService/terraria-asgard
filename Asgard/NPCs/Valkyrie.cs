using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.NPCs
{
    public class Valkyrie : ModNPC
    {
        public override void SetStaticDefaults()
        {
            Main.npcFrameCount[Type] = 4;
        }

        public override void SetDefaults()
        {
            NPC.width = 48;
            NPC.height = 50;
            NPC.damage = 44;
            NPC.defense = 12;
            NPC.lifeMax = 190;
            NPC.HitSound = new SoundStyle("Asgard/Sounds/valkyrie_hit", 2) { MaxInstances = 3 };
            NPC.DeathSound = new SoundStyle("Asgard/Sounds/valkyrie_death", 2) { Volume = 0.8f, MaxInstances = 4 };
            NPC.knockBackResist = 0.2f;
            NPC.value = 600.0f;
            NPC.aiStyle = NPCAIStyleID.Bat;
            AIType = NPCID.CaveBat;
            AnimationType = NPCID.CaveBat;
            NPC.noGravity = true;
        }

        public override float SpawnChance(NPCSpawnInfo spawnInfo)
        {
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.YggdrasilArea))
            {
                return 0.4f;
            }
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.ValhallaHallArea))
            {
                return 0.3f;
            }
            return spawnInfo.Player.ZoneOverworldHeight ? 0.03f : 0f;
        }

        public override void ModifyNPCLoot(NPCLoot npcLoot)
        {
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.ValkyrieFeather>(), 1, 1, 3));
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.ValkyrieSpear>(), 20, 1, 1));
            npcLoot.Add(ItemDropRule.Common(ItemID.SilverCoin, 1, 20, 60));
        }
    }
}
