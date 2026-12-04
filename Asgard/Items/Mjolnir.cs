using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class Mjolnir : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 44;
            Item.height = 44;
            Item.rare = ItemRarityID.Pink;
            Item.value = 150000;
            Item.damage = 62;
            Item.DamageType = DamageClass.Melee;
            Item.useTime = 34;
            Item.useAnimation = 34;
            Item.useStyle = ItemUseStyleID.Swing;
            Item.knockBack = 9.0f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/swing_mjolnir", 3) { MaxInstances = 4 };
            Item.autoReuse = true;
        }

        public override void ModifyHitNPC(Player player, NPC target, ref NPC.HitModifiers modifiers)
        {
            if (target.type == ModContent.NPCType<NPCs.Draugr>() || target.type == ModContent.NPCType<NPCs.Jotunn>())
            {
                modifiers.FinalDamage *= 1.4f;
            }
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.ThunderIron>(), 14).AddIngredient(ItemID.HallowedBar, 8).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 6).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
