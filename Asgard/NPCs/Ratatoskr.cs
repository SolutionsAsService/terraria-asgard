using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.NPCs
{
    /// <summary>A passive wanderer: it uses the vanilla bunny's AI and frame layout (seven frames), does no harm and is never hunted by the guild, only observed.</summary>
    public class Ratatoskr : ModNPC
    {
        public override void SetStaticDefaults()
        {
            Main.npcFrameCount[Type] = 7;
            NPCID.Sets.CountsAsCritter[Type] = true;
        }

        public override void SetDefaults()
        {
            NPC.width = 26;
            NPC.height = 20;
            NPC.damage = 0;
            NPC.defense = 0;
            NPC.lifeMax = 10;
            NPC.HitSound = new SoundStyle("Asgard/Sounds/squirrel_hit", 2) { Volume = 0.8f, MaxInstances = 4 };
            NPC.DeathSound = new SoundStyle("Asgard/Sounds/squirrel_death", 2) { Volume = 0.8f, MaxInstances = 4 };
            NPC.knockBackResist = 0.5f;
            NPC.friendly = true;
            NPC.aiStyle = NPCAIStyleID.Passive;
            AIType = NPCID.Bunny;
            AnimationType = NPCID.Bunny;
        }

        public override float SpawnChance(NPCSpawnInfo spawnInfo)
        {
            return spawnInfo.Player.ZoneOverworldHeight ? 0.15f : 0f;
        }
    }
}
