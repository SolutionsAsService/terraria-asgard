using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Head)]
    public class ValkyrieHelm : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 70000;
            Item.rare = ItemRarityID.Lime;
            Item.defense = 10;
        }

        public override void UpdateEquip(Player player)
        {
            player.statManaMax2 += 40;
            player.noFallDmg = true;
        }

        public override bool IsArmorSet(Item head, Item body, Item legs)
        {
            return head.type == ModContent.ItemType<ValkyrieHelm>() && body.type == ModContent.ItemType<ValkyrieCuirass>() && legs.type == ModContent.ItemType<ValkyrieSkirt>();
        }

        public override void UpdateArmorSet(Player player)
        {
            player.setBonus = Language.GetTextValue("Mods.Asgard.SetBonus.ValkyrieArmor");
            player.statManaMax2 += 60;
            player.maxMinions += 1;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.ValkyrieFeather>(), 10).AddIngredient(ItemID.SilverBar, 10).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 6).AddTile(TileID.Anvils).Register();
        }
    }
}
