using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.NPCs
{
    public class Warg : ModNPC
    {
        public override void SetStaticDefaults()
        {
            Main.npcFrameCount[Type] = 3;
        }

        public override void SetDefaults()
        {
            NPC.width = 52;
            NPC.height = 34;
            NPC.damage = 36;
            NPC.defense = 8;
            NPC.lifeMax = 130;
            NPC.HitSound = new SoundStyle("Asgard/Sounds/warg_hit", 2) { Volume = 0.9f, MaxInstances = 4 };
            NPC.DeathSound = new SoundStyle("Asgard/Sounds/warg_death");
            NPC.knockBackResist = 0.3f;
            NPC.value = 200.0f;
            NPC.aiStyle = NPCAIStyleID.Fighter;
            AIType = NPCID.Zombie;
            AnimationType = NPCID.Zombie;
        }

        public override float SpawnChance(NPCSpawnInfo spawnInfo)
        {
            if (Systems.AsgardWorld.InArea(spawnInfo.Player, Systems.AsgardWorld.YggdrasilArea))
            {
                return 0.5f;
            }
            return spawnInfo.Player.ZoneOverworldHeight ? 0.06f : 0f;
        }

        public override void ModifyNPCLoot(NPCLoot npcLoot)
        {
            npcLoot.Add(ItemDropRule.Common(ModContent.ItemType<Items.WargPelt>(), 2, 1, 2));
            npcLoot.Add(ItemDropRule.Common(ItemID.Bone, 3, 1, 1));
        }
    }
}
