/*
  Warnings:

  - A unique constraint covering the columns `[apikey]` on the table `UserPermission` will be added. If there are existing duplicate values, this will fail.

*/
-- AlterTable
ALTER TABLE `UserPermission` ADD COLUMN `apikey` VARCHAR(191) NULL;

-- CreateIndex
CREATE UNIQUE INDEX `UserPermission_apikey_key` ON `UserPermission`(`apikey`);
