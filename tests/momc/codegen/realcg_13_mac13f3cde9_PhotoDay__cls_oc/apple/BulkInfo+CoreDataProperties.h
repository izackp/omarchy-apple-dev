//
//  BulkInfo+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".BulkInfo+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface BulkInfo (CoreDataProperties)

+ (NSFetchRequest<BulkInfo *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *expiresAt;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *notes;
@property (nullable, nonatomic, retain) OrderAddress *address;

@end

NS_ASSUME_NONNULL_END
