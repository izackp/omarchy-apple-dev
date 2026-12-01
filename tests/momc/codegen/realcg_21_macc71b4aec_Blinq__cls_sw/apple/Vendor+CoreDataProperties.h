//
//  Vendor+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Vendor+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Vendor (CoreDataProperties)

+ (NSFetchRequest<Vendor *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSNumber *identifier;
@property (nullable, nonatomic, copy) NSString *name;

@end

NS_ASSUME_NONNULL_END
