//
//  GiftCard+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "GiftCard+CoreDataProperties.h"

@implementation GiftCard (CoreDataProperties)

+ (NSFetchRequest<GiftCard *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"GiftCard"];
}

@dynamic amountCents;
@dynamic createdAt;
@dynamic expiration;
@dynamic identifier;
@dynamic jobID;
@dynamic jobName;
@dynamic name;
@dynamic num;
@dynamic remainingAmountCents;
@dynamic studioID;
@dynamic studioName;
@dynamic updatedAt;
@dynamic cart;

@end
