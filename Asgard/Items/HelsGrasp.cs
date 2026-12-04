using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class HelsGrasp : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 46;
            Item.height = 58;
            Item.rare = ItemRarityID.Red;
            Item.value = 180000;
            Item.damage = 66;
            Item.DamageType = DamageClass.Magic;
            Item.mana = 14;
            Item.noMelee = true;
            Item.useTime = 24;
            Item.useAnimation = 24;
            Item.useStyle = ItemUseStyleID.Shoot;
            Item.knockBack = 3.0f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/hel_grasp", 2) { MaxInstances = 3 };
            Item.autoReuse = true;
            Item.shoot = ModContent.ProjectileType<Projectiles.ThorBolt>();
            Item.shootSpeed = 12.0f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.HelsCrownShard>(), 10).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 8).AddIngredient(ItemID.Ectoplasm, 6).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
