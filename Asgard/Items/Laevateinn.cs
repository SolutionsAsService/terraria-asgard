using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class Laevateinn : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 52;
            Item.height = 52;
            Item.rare = ItemRarityID.Red;
            Item.value = 200000;
            Item.damage = 78;
            Item.DamageType = DamageClass.Melee;
            Item.useTime = 26;
            Item.useAnimation = 26;
            Item.useStyle = ItemUseStyleID.Swing;
            Item.knockBack = 7.0f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/swing_laevateinn", 3) { MaxInstances = 4 };
            Item.autoReuse = true;
        }

        public override void ModifyHitNPC(Player player, NPC target, ref NPC.HitModifiers modifiers)
        {
            if (false)
            {
                modifiers.FinalDamage *= 1.4f;
            }
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.EmberOfMuspelheim>(), 12).AddIngredient(ModContent.ItemType<Items.ThunderIron>(), 10).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 8).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
