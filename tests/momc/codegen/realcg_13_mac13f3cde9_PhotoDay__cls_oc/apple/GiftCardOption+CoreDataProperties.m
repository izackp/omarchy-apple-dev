//
//  GiftCardOption+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "GiftCardOption+CoreDataProperties.h"

@implementation GiftCardOption (CoreDataProperties)

+ (NSFetchRequest<GiftCardOption *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"GiftCardOption"];
}

@dynamic amountCents;
@dynamic createdAt;
@dynamic desc;
@dynamic identifier;
@dynamic name;
@dynamic updatedAt;

@end
