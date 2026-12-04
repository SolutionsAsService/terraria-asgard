using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Head)]
    public class HelCowl : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 120000;
            Item.rare = ItemRarityID.Red;
            Item.defense = 12;
        }

        public override void UpdateEquip(Player player)
        {
            player.statManaMax2 += 60;
        }

        public override bool IsArmorSet(Item head, Item body, Item legs)
        {
            return head.type == ModContent.ItemType<HelCowl>() && body.type == ModContent.ItemType<HelShroud>() && legs.type == ModContent.ItemType<HelWraps>();
        }

        public override void UpdateArmorSet(Player player)
        {
            player.setBonus = Language.GetTextValue("Mods.Asgard.SetBonus.HelArmor");
            player.statManaMax2 += 100;
            player.GetDamage(DamageClass.Generic) += 0.1f;
            player.maxMinions += 2;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.HelsCrownShard>(), 6).AddIngredient(ModContent.ItemType<Items.FrostGiantTear>(), 3).AddIngredient(ItemID.Silk, 8).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
