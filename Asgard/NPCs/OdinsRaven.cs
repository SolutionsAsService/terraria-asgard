using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.NPCs
{
    public class OdinsRaven : ModNPC
    {
        public override void SetStaticDefaults()
        {
            Main.npcFrameCount[Type] = 4;
        }

        public override void SetDefaults()
        {
            NPC.width = 40;
            NPC.height = 34;
            NPC.damage = 20;
            NPC.defense = 2;
            NPC.lifeMax = 40;
            NPC.HitSound = new SoundStyle("Asgard/Sounds/raven_hit", 2) { Volume = 0.8f, MaxInstances = 4 };
            NPC.DeathSound = new SoundStyle("Asgard/Sounds/raven_death", 2) { Volume = 0.8f, MaxInstances = 4 };
            NPC.knockBackResist = 0.7f;
            NPC.value = 80.0f;
            NPC.aiStyle = NPCAIStyleID.Bat;
            AIType = NPCID.CaveBat;
            AnimationType = NPCID.CaveBat;
            NPC.noGravity = true;
        }

        public override float SpawnChance(NPCSpawnInfo spawnInfo)
        {
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.ValhallaHallArea))
            {
                return 0.6f;
            }
            return spawnInfo.Player.ZoneOverworldHeight ? 0.04f : 0f;
        }

        public override void ModifyNPCLoot(NPCLoot npcLoot)
        {
            npcLoot.Add(ItemDropRule.Common(ItemID.Feather, 1, 1, 3));
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.RavenCharm>(), 40, 1, 1));
        }
    }
}
